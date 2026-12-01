#!/usr/bin/env python3
"""判定済みの候補一覧から、変更履歴の Ver.7.0 系の項を生成する。

入力  : meta/changelog_candidates.csv と meta/changelog_manual_entries.csv
出力  : source/_generated/release_notes_v70.rst（--version 7.0）
        source/_generated/release_notes_v701.rst（--version 7.0.1）
        en/source/_generated/release_notes_v70*.rst（--lang en）

どの版の項に載せるかは CSV の `版` 列で決める。空欄は Ver.7.0 として扱う
（`版` 列は Ver.7.0.1 のときに足したので、それ以前に判定した行は空欄のまま）。

既存の source/release_notes.rst（Ver.6.1.2 以前）と同じ書式に揃える。
見出し（画面・エンジン）ごとの箇条書きで、各見出しの後ろに行ブロック | を置く。
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import rst  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
DEFAULT_CANDIDATES = REPO / "meta" / "changelog_candidates.csv"
DEFAULT_MANUAL = REPO / "meta" / "changelog_manual_entries.csv"
DEFAULT_VERSION = "7.0"

# 見出しの並び順。画面系を先に、計算エンジンを後に置く。
# ここに無い見出しは、この一覧の後ろに並ぶ。
GROUP_ORDER = [
    "サインアップ", "サインイン", "招待画面", "ダッシュボード",
    "Material の登録", "Material 詳細画面", "モデリング画面",
    "計算 Job の登録", "計算 Job の実行", "Property", "計算結果の可視化",
    "ファイル", "ヘッダーメニュー", "全般",
    "Quantum ESPRESSO", "OpenMX", "RSDFT", "LAMMPS", "GROMACS",
    "ASE", "FLARE", "SPRKKR", "Quloud-Mag", "RadonPy", "Psi4", "hybmd", "DFT-1/2",
]

# 見出しの英語。並び順は GROUP_ORDER（日本語）のまま使う。
GROUP_EN: dict[str, str] = {
    "サインアップ": "Sign-up",
    "サインイン": "Sign-in",
    "招待画面": "Invitation screen",
    "ダッシュボード": "Home screen",
    "Material の登録": "Registering a Material",
    "Material 詳細画面": "Material details screen",
    "モデリング画面": "Modeling screen",
    "計算 Job の登録": "Creating calculation Jobs",
    "計算 Job の実行": "Running calculation Jobs",
    "Property": "Property",
    "計算結果の可視化": "Visualizing calculation results",
    "ファイル": "Files",
    "ヘッダーメニュー": "Header menu",
    "全般": "General",
    "Quantum ESPRESSO": "Quantum ESPRESSO",
    "OpenMX": "OpenMX",
    "RSDFT": "RSDFT",
    "LAMMPS": "LAMMPS",
    "GROMACS": "GROMACS",
    "ASE": "ASE",
    "FLARE": "FLARE",
    "SPRKKR": "SPRKKR",
    "Quloud-Mag": "Quloud-Mag",
    "RadonPy": "RadonPy",
    "Psi4": "Psi4",
    "hybmd": "HybMD",
    "DFT-1/2": "DFT-1/2",
}

TEXT_COLUMN = {"ja": "掲載文", "en": "掲載文_en"}

# 見出しの中での並び順。
SERIES_ORDER = ["新機能", "変更", "不具合修正", "注意事項"]


def default_output(version: str, lang: str = "ja") -> Path:
    base = REPO / "source" if lang == "ja" else REPO / "en" / "source"
    return base / "_generated" / f"release_notes_v{version.replace('.', '')}.rst"


def load_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def validate(rows: list[dict], lang: str = "ja") -> list[str]:
    """載せると判定した行に見出しと掲載文があるかを確かめる。英語版は掲載文_en と見出しの英語も見る。"""
    errors = []
    for row in rows:
        if row.get("判定") != "載せる":
            continue
        number = row.get("number")
        group = row.get("見出し")
        if not group:
            errors.append(f"#{number}: 見出しが空")
        if not row.get("掲載文"):
            errors.append(f"#{number}: 掲載文が空")
        if lang == "en":
            if not (row.get("掲載文_en") or "").strip():
                errors.append(f"#{number}: 掲載文_en が空")
            if group and group not in GROUP_EN:
                errors.append(f"#{number}: 見出し「{group}」の英語が GROUP_EN に無い")
    return errors


def _group_key(group: str):
    try:
        return (0, GROUP_ORDER.index(group), "")
    except ValueError:
        return (1, 0, group)


def _series_key(series: str) -> int:
    try:
        return SERIES_ORDER.index(series)
    except ValueError:
        return len(SERIES_ORDER)


def row_version(row: dict) -> str:
    return row.get("版") or DEFAULT_VERSION


def render(rows: list[dict], version: str = DEFAULT_VERSION, lang: str = "ja") -> str:
    """判定済みの行から指定した版（既定 Ver.7.0）の項を組み立てる。

    見出し・掲載文は利用者向けの生の文章であり、
    RST のインライン記法（* ` | _ \\）を含みうる。rst.escape() を必ず
    通してから出力する。escape() は空文字/None を "-" にしてしまうため、
    「載せる」なのに見出し/掲載文が空という不備は escape の手前で
    validate() により必ず弾く。main() 経由でも直接呼び出しでも、
    ここで検証してから組み立てるので抜け道はない。
    """
    errors = validate(rows, lang)
    if errors:
        raise ValueError("載せると判定した行に不足があります: " + "; ".join(errors))

    marked = [r for r in rows
              if r.get("判定") == "載せる" and row_version(r) == version]
    grouped: dict[str, list[dict]] = {}
    for row in marked:
        grouped.setdefault(row.get("見出し", ""), []).append(row)

    column = TEXT_COLUMN[lang]
    lines = [f"**Ver.{version}**", "", "|", ""]
    for group in sorted(grouped, key=_group_key):
        label = group if lang == "ja" else GROUP_EN[group]
        lines.append(f"-   {rst.escape(label)}")
        lines.append("")
        for row in sorted(grouped[group], key=lambda r: _series_key(r.get("系統", ""))):
            lines.append(f"    -   {rst.escape(row[column])}")
        lines.append("")
        lines.append("    |")
        lines.append("")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidates", type=Path, default=DEFAULT_CANDIDATES)
    parser.add_argument("--manual", type=Path, default=DEFAULT_MANUAL)
    parser.add_argument("--version", default=DEFAULT_VERSION)
    parser.add_argument("--lang", choices=["ja", "en"], default="ja")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    output = args.output or default_output(args.version, args.lang)

    rows = load_rows(args.candidates) + load_rows(args.manual)
    if not rows:
        print(f"候補がありません: {args.candidates}", file=sys.stderr)
        return 1

    errors = validate(rows, args.lang)
    if errors:
        print("載せると判定した行に不足があります:", file=sys.stderr)
        for e in errors:
            print(f"  {e}", file=sys.stderr)
        return 1

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render(rows, args.version, args.lang), encoding="utf-8")
    mine = [r for r in rows if row_version(r) == args.version]
    marked = sum(1 for r in mine if r.get("判定") == "載せる")
    print(f"wrote {output}  掲載 {marked} 件 / 候補 {len(mine)} 件")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
