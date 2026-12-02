#!/usr/bin/env python3
"""英語版（en/）の原稿が日本語版（source/）と揃っているかを検査する。

使い方:
    python tools/check_en.py check [--only 章 ...]   # 構造の食い違いと、古くなった章
    python tools/check_en.py mark 章 [章 ...]        # 英語版を直した章の、日本語版のハッシュを台帳に記録する
    python tools/check_en.py html [出力先]           # ビルド後の英語版 HTML に日本語が残っていないか

台帳は meta/en_sync.csv。章ごとに「訳した時点の日本語版の原稿の sha256」を持つ。
日本語版の章を直すとハッシュが変わり、check がその章を古いと報告する。
構造（節の階層・図・include・:ref: ラベル・冒頭の版数と確認日）は毎回突き合わせる。
英語版で省く図は章ごとに台帳で指定する。
文の中身の食い違いは構造からは分からないので、ハッシュで拾う。
章の名前は index.rst の toctree の名前（例 calculation）。index.rst 自体は「index」。
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import html as htmllib
import re
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = Path(__file__).resolve().parent.parent
JA_INDEX = REPO / "index.rst"
EN_INDEX = REPO / "en" / "index.rst"
JA_DIR = REPO / "source"
EN_DIR = REPO / "en" / "source"
SYNC_CSV = REPO / "meta" / "en_sync.csv"
OMISSIONS_CSV = REPO / "meta" / "en_figure_omissions.csv"
HTML_DIR = REPO / "_build" / "html" / "en"

SYNC_FIELDS = ["章", "日本語版のsha256", "訳した日", "備考"]
INDEX = "index"

_RULE = re.compile(r"^([=\-#+~^*])\1{2,}\s*$")
_FIGURE = re.compile(r"^\s*\.\. (?:figure|image):: (\S+)")
_INCLUDE = re.compile(r"^\s*\.\. include:: (\S+)")
_LABEL = re.compile(r"^\.\. _([^:]+):\s*$")
_TOC = re.compile(r"^\s+(source/[A-Za-z0-9_]+)\s*$")
_JA_NOTE = re.compile(
    r"Quloud Ver\.([0-9.]+) を対象としています。記載内容の確認日は (\d{4}) 年 (\d{1,2}) 月 (\d{1,2}) 日")
_EN_NOTE = re.compile(r"Quloud Ver\.([0-9.]+) \(checked on ([A-Z][a-z]+) (\d{1,2}), (\d{4})\)")
_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
           "September", "October", "November", "December"]

JAPANESE = re.compile(r"[\u3000-\u303f぀-ヿ㐀-䶿一-鿿！-｠]+")
HTML_ALLOWED = {
    "日本語",  # 言語切り替えリンク
    "実行中",  # 転送前のファイルには英語の画面でもこのラベルが日本語で表示される。
}
HTML_SKIP_NAMES = {"search.html", "genindex.html"}
HTML_SKIP_DIRS = {"_static", "_sources", ".doctrees", "_images"}


@dataclass
class Structure:
    headings: list[str]
    figures: list[str]
    includes: list[str]
    labels: list[str]
    note: tuple[str, int, int, int] | None


def structure(text: str, lang: str) -> Structure:
    lines = text.splitlines()
    headings: list[str] = []
    i = 0
    while i + 2 < len(lines):
        top, bottom = _RULE.match(lines[i]), _RULE.match(lines[i + 2])
        title = lines[i + 1]
        if top and bottom and top.group(1) == bottom.group(1) and title.strip() and not _RULE.match(title):
            headings.append(top.group(1))
            i += 3
            continue
        i += 1
    figures = [Path(m.group(1)).name for line in lines if (m := _FIGURE.match(line))]
    includes = [m.group(1) for line in lines if (m := _INCLUDE.match(line))]
    labels = [m.group(1) for line in lines if (m := _LABEL.match(line))]
    flat = " ".join(text.split())
    note = None
    if lang == "ja":
        m = _JA_NOTE.search(flat)
        if m:
            note = (m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)))
    else:
        m = _EN_NOTE.search(flat)
        if m and m.group(2) in _MONTHS:
            note = (m.group(1), int(m.group(4)), _MONTHS.index(m.group(2)) + 1, int(m.group(3)))
    return Structure(headings, figures, includes, labels, note)


def compare(ja: Structure, en: Structure) -> list[str]:
    problems = []
    if ja.headings != en.headings:
        problems.append(f"見出しの階層が違う: 日本語 {''.join(ja.headings)} / 英語 {''.join(en.headings)}")
    if ja.figures != en.figures:
        problems.append(f"図が違う: 日本語 {ja.figures} / 英語 {en.figures}")
    if ja.includes != en.includes:
        problems.append(f"include が違う: 日本語 {ja.includes} / 英語 {en.includes}")
    if ja.labels != en.labels:
        problems.append(f":ref: ラベルが違う: 日本語 {ja.labels} / 英語 {en.labels}")
    if ja.note != en.note:
        problems.append(f"冒頭の版数・確認日が違う: 日本語 {ja.note} / 英語 {en.note}")
    return problems


def toctree(text: str) -> list[str]:
    return [m.group(1) for line in text.splitlines() if (m := _TOC.match(line))]


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _ja_path(chapter: str) -> Path:
    return JA_INDEX if chapter == INDEX else JA_DIR / f"{chapter}.rst"


def _en_path(chapter: str) -> Path:
    return EN_INDEX if chapter == INDEX else EN_DIR / f"{chapter}.rst"


def _chapters() -> list[str]:
    return [INDEX] + [Path(e).name for e in toctree(JA_INDEX.read_text(encoding="utf-8"))]


def _read_sync() -> dict[str, dict[str, str]]:
    if not SYNC_CSV.exists():
        return {}
    with SYNC_CSV.open(encoding="utf-8", newline="") as f:
        return {row["章"]: row for row in csv.DictReader(f)}


def load_omissions() -> dict[str, set[str]]:
    omissions: dict[str, set[str]] = {}
    if OMISSIONS_CSV.exists():
        with OMISSIONS_CSV.open(encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                omissions.setdefault(row["章"], set()).add(row["画像"])
    return omissions


def _write_sync(rows: dict[str, dict[str, str]]) -> None:
    order = {name: i for i, name in enumerate(_chapters())}
    SYNC_CSV.parent.mkdir(parents=True, exist_ok=True)
    with SYNC_CSV.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=SYNC_FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(sorted(rows.values(), key=lambda r: order.get(r["章"], len(order))))


def check(only: list[str] | None = None) -> int:
    problems: list[str] = []
    ja_toc = toctree(JA_INDEX.read_text(encoding="utf-8"))
    en_toc = toctree(EN_INDEX.read_text(encoding="utf-8")) if EN_INDEX.exists() else []
    if ja_toc != en_toc:
        problems.append(f"index: toctree が違う: 日本語 {ja_toc} / 英語 {en_toc}")

    names = _chapters()
    if only:
        unknown = sorted(set(only) - set(names))
        if unknown:
            print(f"知らない章: {unknown}", file=sys.stderr)
            return 2
        names = [n for n in names if n in only]

    sync = _read_sync()
    omissions = load_omissions()
    for chapter in names:
        if chapter != INDEX:
            ja_s = structure(_ja_path(chapter).read_text(encoding="utf-8"), "ja")
            omitted = omissions.get(chapter, set())
            missing = sorted(omitted.difference(ja_s.figures))
            if missing:
                problems.append(f"{chapter}: 英語版で外すと台帳にある図が日本語版に無い: {missing}")
            en = _en_path(chapter)
            if not en.exists():
                problems.append(f"{chapter}: 英語版の原稿が無い（{en.relative_to(REPO) if en.is_relative_to(REPO) else en}）")
                continue
            en_s = structure(en.read_text(encoding="utf-8"), "en")
            remaining = sorted(omitted.intersection(en_s.figures))
            if remaining:
                problems.append(f"{chapter}: 英語版で外すと台帳にある図が残っている: {remaining}")
            ja_s.figures = [figure for figure in ja_s.figures if figure not in omitted]
            problems += [f"{chapter}: {p}" for p in compare(ja_s, en_s)]
        row = sync.get(chapter)
        digest = _sha256(_ja_path(chapter))
        if row is None:
            problems.append(f"{chapter}: 台帳に無い（未翻訳。訳したら make en-mark CH={chapter}）")
        elif row["日本語版のsha256"] != digest:
            problems.append(f"{chapter}: {row['訳した日']} の翻訳の後に日本語版が変わった"
                            f"（英語版を直して make en-mark CH={chapter}）")

    if problems:
        print("英語版が日本語版と揃っていない:", file=sys.stderr)
        for p in problems:
            print(f"  - {p}", file=sys.stderr)
        return 1
    print(f"check-en: OK（{len(names)} 章）")
    return 0


def mark(chapters: list[str]) -> int:
    names = _chapters()
    unknown = sorted(set(chapters) - set(names))
    if unknown:
        print(f"知らない章: {unknown}（候補: {' '.join(names)}）", file=sys.stderr)
        return 2
    rows = _read_sync()
    today = datetime.now(ZoneInfo("Asia/Tokyo")).date().isoformat()
    for chapter in chapters:
        prev = rows.get(chapter, {})
        rows[chapter] = {"章": chapter, "日本語版のsha256": _sha256(_ja_path(chapter)),
                         "訳した日": today, "備考": prev.get("備考", "")}
    _write_sync(rows)
    print(f"{SYNC_CSV.name}: {' '.join(chapters)} を {today} で記録した")
    return 0


def html_leaks(html_dir: Path) -> list[tuple[str, list[str]]]:
    leaks = []
    for path in sorted(html_dir.rglob("*.html")):
        rel = path.relative_to(html_dir)
        if rel.name in HTML_SKIP_NAMES or (rel.parts and rel.parts[0] in HTML_SKIP_DIRS):
            continue
        raw = path.read_text(encoding="utf-8")
        attrs = " ".join(re.findall(r'\b(?:alt|title|aria-label)="([^"]*)"', raw))
        text = re.sub(r"<(script|style)\b.*?</\1>", " ", raw, flags=re.S | re.I)
        text = htmllib.unescape(re.sub(r"<[^>]+>", " ", text)) + " " + htmllib.unescape(attrs)
        found = sorted({m.group() for m in JAPANESE.finditer(text)} - HTML_ALLOWED)
        if found:
            leaks.append((rel.as_posix(), found))
    return leaks


def html(html_dir: Path) -> int:
    if not html_dir.exists():
        print(f"{html_dir} が無い。先に make strict を実行する。", file=sys.stderr)
        return 2
    leaks = html_leaks(html_dir)
    if leaks:
        print("英語版の HTML に日本語が残っている:", file=sys.stderr)
        for rel, found in leaks:
            print(f"  - {rel}: {' / '.join(found[:8])}{' …' if len(found) > 8 else ''}", file=sys.stderr)
        return 1
    print("check-en html: OK（英語版の HTML に日本語は無い）")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p_check = sub.add_parser("check")
    p_check.add_argument("--only", nargs="+")
    p_mark = sub.add_parser("mark")
    p_mark.add_argument("chapters", nargs="+")
    p_html = sub.add_parser("html")
    p_html.add_argument("dir", nargs="?", type=Path, default=HTML_DIR)
    args = parser.parse_args()
    if args.command == "check":
        return check(args.only)
    if args.command == "mark":
        return mark(args.chapters)
    return html(args.dir)


if __name__ == "__main__":
    raise SystemExit(main())
