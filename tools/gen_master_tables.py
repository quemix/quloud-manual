#!/usr/bin/env python3
"""マスタデータの dump から Sphinx 用の RST 表を生成する。

入力  : meta/master_dump.json（tools/dump_master.sh が作る）
出力  : source/_generated/**.rst（日本語）または en/source/_generated/*.rst（英語）

出力は生成物なので手で編集しない。章本文からは .. include:: で取り込む。
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import rst  # noqa: E402
from table_texts import JA, EnTexts, load_artifact_descriptions  # noqa: E402

SCRIPT = "tools/gen_master_tables.py"
REPO = Path(__file__).resolve().parent.parent
DEFAULT_DUMP = REPO / "meta" / "master_dump.json"
DEFAULT_OUT = REPO / "source" / "_generated"
DEFAULT_OUT_EN = REPO / "en" / "source" / "_generated"
DEFAULT_ARTIFACT_EN = REPO / "tools" / "artifact_descriptions_en.csv"


class MissingEnglish(Exception):
    """英語版の表に要る英語が無い。items に何が無いかを持つ。"""

    def __init__(self, items: list[str]):
        super().__init__(f"英語が無い項目が {len(items)} 件")
        self.items = items


# 比較、リテラルの配列への includes、同じ項目の選択肢を並べる OR に限る。
_KEY = r"[A-Za-z0-9_]+"
_STRING = r"""(?:'[^'\\]*'|"[^"\\]*")"""
_VALUE = rf"(?:{_STRING}|-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?|true|false)"
_CLAUSE = re.compile(rf"params\.({_KEY})\s*(===|!==)\s*({_VALUE})")
_INCLUDES = re.compile(
    rf"(!?)\[\s*({_VALUE}(?:\s*,\s*{_VALUE})*)\s*\]\.includes\(\s*params\.({_KEY})\s*\)"
)
_SAME_KEY_OR = re.compile(
    rf"params\.({_KEY})\s*===\s*{_VALUE}(?:\s*\|\|\s*params\.\1\s*===\s*{_VALUE})+"
)


# --- 値の整形 -------------------------------------------------------------

def format_default(value, t=JA) -> str:
    if value is None or value == "":
        return "-"
    if isinstance(value, (list, dict)) and not value:
        return "-"
    if isinstance(value, bool):
        return t.enabled if value else t.disabled
    if isinstance(value, (list, dict)):
        return f"``{json.dumps(value, ensure_ascii=False)}``"
    return f"``{value}``"


def format_validation(rules, t=JA) -> str:
    if not rules:
        return "-"
    parts: list[str] = []
    lo, hi = rules.get("min"), rules.get("max")
    if lo is not None and hi is not None:
        parts.append(t.range_both(lo, hi))
    elif lo is not None:
        parts.append(t.range_min(lo))
    elif hi is not None:
        parts.append(t.range_max(hi))
    if rules.get("step") is not None:
        parts.append(t.step(rules["step"]))
    if rules.get("required"):
        parts.append(t.required)
    return t.list_sep.join(parts) if parts else "-"


def _option_label(option: dict, t=JA) -> str:
    return t.pick(option, "label") or str(option.get("value"))


def format_options(options, t=JA) -> str:
    if not options:
        return "-"
    return " / ".join(
        t.option(rst.escape(_option_label(o, t)), o.get("value")) for o in options
    )


def _condition_value(param: dict, token: str, t=JA) -> str:
    quoted = token.startswith(("'", '"'))
    raw = token[1:-1] if quoted else token
    value = raw if quoted else json.loads(raw)
    options = param.get("options") or []
    for option in options:
        candidate = option.get("value")
        if type(candidate) is type(value) and candidate == value:
            return rst.escape(_option_label(option, t))
    # 同じ選択肢が数値と文字列の両方で保存されることがある。
    for option in options:
        if str(option.get("value")) == raw:
            return rst.escape(_option_label(option, t))
    label = {"true": t.enabled, "false": t.disabled}.get(raw, raw) if not quoted else raw
    return rst.escape(label)


def _choice_clause(key: str, tokens: list[str], params_by_key: dict, negated: bool, t=JA) -> str:
    param = params_by_key.get(key) or {}
    key_label = rst.escape(t.pick(param, "label") or key)
    labels = list(dict.fromkeys(_condition_value(param, token, t) for token in tokens))
    return t.choice(key_label, labels, negated)


def format_condition(condition, params_by_key: dict, t=JA) -> str:
    """表示条件を読める文にする。式全体を解釈できない場合は原文を返す。"""
    if not condition:
        return "-"
    alternatives = _SAME_KEY_OR.fullmatch(condition.strip())
    if alternatives:
        tokens = [m.group(3) for m in _CLAUSE.finditer(alternatives.group())]
        return t.finish([_choice_clause(alternatives.group(1), tokens, params_by_key, False, t)])

    rendered: list[str] = []
    start = 0
    for separator in re.finditer(rf"{_STRING}|&&|\Z", condition):
        if separator.group() not in ("&&", ""):
            continue  # 引用符の中の && は値の一部
        clause = condition[start:separator.start()].strip()
        start = separator.end()
        includes = _INCLUDES.fullmatch(clause)
        if includes:
            negated, values, key = includes.groups()
            rendered.append(_choice_clause(key, re.findall(_VALUE, values), params_by_key,
                                           bool(negated), t))
            continue
        comparison = _CLAUSE.fullmatch(clause)
        if not comparison:
            return f"``{condition}``"
        key, op, token = comparison.groups()
        param = params_by_key.get(key) or {}
        key_label = rst.escape(t.pick(param, "label") or key)
        value_label = _condition_value(param, token, t)
        if op == "===":
            rendered.append(t.equals(key_label, value_label))
        elif value_label == t.enabled:
            rendered.append(t.equals(key_label, t.disabled))
        elif value_label == t.disabled:
            rendered.append(t.equals(key_label, t.enabled))
        else:
            rendered.append(t.not_equals(key_label, value_label))
    return t.finish(rendered)


# --- 表の生成 -------------------------------------------------------------

def _engine_name(dump: dict, code: str) -> str:
    for e in dump.get("engines", []):
        if e["code"] == code:
            return e.get("name") or code
    return code


def _capability_name(dump: dict, code: str, t=JA) -> str:
    for c in dump.get("capabilities", []):
        if c["code"] == code:
            return t.pick(c, "name") or code
    return code


def _cap_names(dump: dict, t=JA) -> dict:
    return {c["code"]: t.pick(c, "name") or c["code"] for c in dump.get("capabilities", [])}


def _param_rows(params: list, params_by_key: dict, t=JA) -> list[list[str]]:
    rows = []
    for p in sorted(params, key=lambda x: x.get("sort_order") or 0):
        rows.append([
            rst.escape(t.pick(p, "label")),
            f"``{p['key']}``",
            t.input_types.get(p.get("input_type"), rst.escape(p.get("input_type"))),
            rst.escape(p.get("unit")),
            format_default(p.get("default_value"), t),
            format_validation(p.get("validation_rules"), t),
            format_options(p.get("options"), t),
            format_condition(p.get("condition"), params_by_key, t),
        ])
    return rows


PARAM_WIDTHS = [18, 16, 8, 6, 12, 16, 22, 22]


def render_engine_matrix(dump: dict, t=JA) -> str:
    # engine_capability.visible は列に出さない。マスタでは「UI 表示フラグ」だが、
    # Ver.7.0 の画面でこのフラグを見ているのは /api/capabilities（Job 検索の
    # ソフトウェア絞り込みリスト）だけで、「ジョブ作成」で選べるかどうかとは
    # 対応していない。実測では visible=false の matdyn_disp / matdyn_dos が
    # 選択できるテンプレート「フォノンバンド」「フォノン状態密度」の代表
    # capability であり、逆に visible=true の bands は単独では選べない。
    # ○/× を出すと読者に「使えない機能」と読まれるので列自体を落とす。
    rows = []
    for ec in dump["engine_capabilities"]:
        rows.append([
            rst.escape(_engine_name(dump, ec["engine"])),
            f"``{ec['engine']}``",
            rst.escape(_capability_name(dump, ec["capability"], t)),
            f"``{ec['capability']}``",
            rst.escape(t.pick(ec, "ui_group_label")),
        ])
    return (
        rst.header_comment(dump, SCRIPT)
        + rst.list_table(
            t.engine_matrix_headers,
            rows,
            widths=[22, 14, 28, 20, 16],
        )
    )


def _compute_steps(template: dict) -> list:
    """計算のステップだけを返す。

    role が付いているステップは計算ではなく入力の選択（既存 Job や構造を選ばせる
    タブ）。create2.vue の computeSteps と同じ判定にする。全ステップが選択用の
    場合は元のリストを返す（create2.vue も同じフォールバックをしている）。
    """
    steps = [s for s in template.get("steps", []) if not s.get("role")]
    return steps or template.get("steps", [])


def render_calc_list(dump: dict, t=JA) -> str:
    """「ジョブ作成」の選択ダイアログに出る組み合わせの一覧。

    ダイアログが見せるのはテンプレート名（name_ja）ではなく、
    「計算ソフト」＝ステップが使うエンジンの表示名、
    「計算機能」＝テンプレートの代表 capability の名称。
    テンプレート名で表を作ると画面と一致しないので、ダイアログと同じ組み立てにする。
    """
    engines = {e["code"]: e.get("name") or e["code"] for e in dump.get("engines", [])}
    caps = _cap_names(dump, t)

    rows = []
    for template in dump.get("workflow_templates", []):
        if not template.get("enabled"):
            continue
        steps = _compute_steps(template)
        engine_label = " + ".join(dict.fromkeys(engines.get(s["engine"], s["engine"]) for s in steps))
        cap_code = template.get("capability")
        step_label = " → ".join(caps.get(s["capability"], s["capability"]) for s in steps)
        rows.append([
            rst.escape(engine_label),
            rst.escape(caps.get(cap_code, cap_code or "-")),
            f"``{cap_code}``" if cap_code else "-",
            rst.escape(step_label),
        ])
    return (
        rst.header_comment(dump, SCRIPT)
        + rst.list_table(
            t.calc_list_headers,
            rows,
            widths=[20, 24, 16, 40],
        )
    )


def _params_body(ec: dict, t=JA) -> str:
    """入力項目の表だけを返す（ヘッダコメントを含まない）。

    表は「ジョブ作成」フォームと同じまとまりで分ける。フォームは
    物理モデル（physical_model_parameters）を先に出し、そのあとに
    capability parameter を param_group ごとにまとめて出す。
    1 つの大きな表にすると、読者が画面のどのまとまりの項目かを追えない。
    """
    params = ec.get("parameters") or []
    physical = ec.get("physical_model_parameters") or []
    params_by_key = {p["key"]: p for p in [*params, *physical]}

    if not params and not physical:
        return t.no_params

    out = []

    # Ver.7.0.3 の「ジョブ作成」は param_group で項目をまとめる。section
    # （basic / advanced）は表示や並び順に使われないため、表の列にも含めない。
    def table(title: str, items: list) -> None:
        out.append(rst.section(rst.escape(title), "~"))
        out.append("\n")
        out.append(rst.list_table(t.param_headers, _param_rows(items, params_by_key, t),
                                  widths=PARAM_WIDTHS))
        out.append("\n")

    if physical:
        table(t.physical_group, physical)

    # param_group の出現順を保つ（フォームも visibleParams の出現順で並べる）。
    for group in dict.fromkeys(p.get("param_group") for p in
                               sorted(params, key=lambda x: x.get("sort_order") or 0)):
        items = [p for p in params if p.get("param_group") == group]
        table(t.param_groups.get(group, group or t.other), items)

    return "".join(out)


def render_params(ec: dict, dump: dict, t=JA) -> str:
    return rst.header_comment(dump, SCRIPT) + _params_body(ec, t)


def render_params_all(dump: dict, t=JA) -> str:
    """全 engine x capability の入力項目を、見出し付きで 1 ファイルにまとめる。

    章から include するのはこのファイルだけにする。params/<engine>_<cap>.rst を
    章ごとに手で並べると、マスタにエンジンや機能が増えたときに漏れる。
    実際、生成した 112 ファイルのうち 110 がどの章からも include されておらず、
    Sphinx に一度もパースされない状態だった（CLAUDE.md §3）。

    見出しの深さはこのリポジトリの階層に合わせる。
    小節（####）= 計算ソフト、小々節（++++）= 機能、その下に render_params が
    出す「~」の見出しが入る。include する側の節（----）の下に置くこと。
    """
    engine_names = {e["code"]: e.get("name") or e["code"] for e in dump.get("engines", [])}
    cap_names = _cap_names(dump, t)

    out = [rst.header_comment(dump, SCRIPT)]
    for engine_code in dict.fromkeys(ec["engine"] for ec in dump["engine_capabilities"]):
        out.append("\n")
        out.append(rst.section(rst.escape(engine_names.get(engine_code, engine_code)), "#"))
        out.append("\n")
        for ec in dump["engine_capabilities"]:
            if ec["engine"] != engine_code:
                continue
            cap = ec["capability"]
            out.append(rst.section(rst.escape(cap_names.get(cap, cap)), "+"))
            out.append("\n")
            # 注記は再生成時に消えないよう、各言語の文言からここで挿入する。
            if (engine_code, cap) in t.params_notes:
                out.append(t.params_notes[(engine_code, cap)])
                out.append("\n")
            out.append(_params_body(ec, t))
            out.append("\n")
    return "".join(out)


RESULT_WIDTHS = [34, 30, 18, 18]


def _results_body(ec: dict, t=JA) -> str:
    """1 つの engine × capability の結果を、結果グループごとの表で返す。

    Ver.7.0.3 の結果項目は説明が全件空なので、表には説明列を設けない。
    グループ分けは画面と同じ単位にする。CreateJobPropertiesService は
    engine_capability_result_group ごとに ParsedResult を 1 件作り、
    parsed-result-summary.vue はそれをカード 1 枚として描く。
    つまり **1 グループ = 結果画面のカード 1 枚**。
    """
    mappings = ec.get("property_mappings") or []
    if not mappings:
        return t.no_results

    out = []
    groups = sorted(
        {(m.get("result_group_sort_order") or 0,
          m.get("result_group_key") or "",
          t.pick(m, "result_group_label") or m.get("result_group_key") or t.other)
         for m in mappings}
    )
    for _order, key, label in groups:
        items = [m for m in mappings if (m.get("result_group_key") or "") == key]
        rows = []
        for m in sorted(items, key=lambda x: x.get("sort_order") or 0):
            rows.append([
                rst.escape(t.pick(m, "label") or m.get("key")),
                f"``{m['key']}``",
                t.input_types.get(m.get("input_type"), rst.escape(m.get("input_type"))),
                rst.escape(m.get("unit")),
            ])
        out.append(rst.section(rst.escape(label), "~"))
        out.append("\n")
        out.append(rst.list_table(t.result_headers, rows, widths=RESULT_WIDTHS))
        out.append("\n")
    return "".join(out)


def render_results_all(dump: dict, t=JA) -> str:
    """全 engine x capability の計算結果を、見出し付きで 1 ファイルにまとめる。

    params_all.rst と同じ理由で束ねる。章側で個別ファイルを並べると、
    マスタに機能が増えたときに漏れる（CLAUDE.md §3）。
    見出しは 小節（####）= 計算ソフト、小々節（++++）= 機能、
    その下の「~」が結果グループ（＝結果画面のカード）。
    """
    engine_names = {e["code"]: e.get("name") or e["code"] for e in dump.get("engines", [])}
    cap_names = _cap_names(dump, t)

    out = [rst.header_comment(dump, SCRIPT)]
    for engine_code in dict.fromkeys(ec["engine"] for ec in dump["engine_capabilities"]):
        out.append("\n")
        out.append(rst.section(rst.escape(engine_names.get(engine_code, engine_code)), "#"))
        out.append("\n")
        for ec in dump["engine_capabilities"]:
            if ec["engine"] != engine_code:
                continue
            cap = ec["capability"]
            out.append(rst.section(rst.escape(cap_names.get(cap, cap)), "+"))
            out.append("\n")
            out.append(_results_body(ec, t))
            out.append("\n")
    return "".join(out)


# Quloud が内部で受け渡すファイル。利用者が読むものではないので表に出さない。
# rsdft.atom / parameters.json / sysinfo.json / QuloudJob.exit_status.json /
# site_property_settings.b64 がこれにあたる（238 件）。description が空なのも
# ほぼこの区分で、落とすと残りの description 充足率は 72% になる。
ARTIFACT_SYSTEM_ROLES = {"system_input", "system_output", "system_aux"}

# マスタの説明に開発用の注記が含まれるファイルは、利用者が扱う内容だけを載せる。
PUBLIC_ARTIFACT_DESCRIPTIONS = {
    "core_wfc": "コア波動関数（filecore）",
    "flare_mdene": "MD エネルギーの時系列（myotf.out から生成）",
    "flare_otf_out": "OTF 実行ログ（エネルギー・温度・不確実性の時系列）",
    "flare_traj_md": "トラジェクトリ（myotf.out から生成）",
    "omx_md_ene": "MD ステップごとのエネルギー・温度・セル情報の表",
    "omx_md_traj": "MD トラジェクトリ（各ステップの時刻・エネルギー・セルベクトルを含む XYZ）",
    "omx_neb_md": "全イメージのアニメーション構造（Image index 形式）",
}

_ANY = re.compile(r"^\^?\.\*")
_NUM = re.compile(r"\[0-9\]\+")
_CASE_CLASS = re.compile(r"\[([A-Za-z])([A-Za-z])\]")
_BRACE_LIST = re.compile(r"^\*\.\{([A-Za-z0-9,]+)\}$")
_ALT = re.compile(r"^\^\(([^()]+)\)\$$")
# {A,B}：出力ファイルの照合は File.fnmatch?（FNM_EXTGLOB）なので、波括弧は「A または B」。
# 入れ子は扱わない（_BRACE_ALTS に合わないので原文のまま出る）。
_BRACE_ALTS = re.compile(r"^\{([^{}]+,[^{}]+)\}$")
_NEGLOOKAHEAD = re.compile(r"^\^\(\?!\.\*\\?\.(.+?)\\?\.\)")


def _unescape(pattern: str, t=JA) -> str:
    """正規表現の断片をファイル名の見た目に戻す。"""
    s = _CASE_CLASS.sub(lambda m: m.group(1).lower()
                        if m.group(1).lower() == m.group(2).lower() else m.group(0), pattern)
    s = _NUM.sub(t.number_token, s)
    s = _ANY.sub(t.name_token, s)
    s = s.replace("\\.", ".").replace("$", "").replace("^", "")
    return s


def format_filename_pattern(pattern, t=JA) -> str:
    r"""filename_pattern を読める形にする。解釈できないものは原文のまま出す。

    マスタの 22 件が正規表現・glob で、素で出すと
    ``^(?!.*\.dft12\.).*\.[uU][pP][fF]$`` のような文字列が「ファイル」列に並ぶ。
    読者は画面やダウンロード一覧で対応するファイルを探せない。

    **解釈できない式は書き換えずに原文を出す。** 推測で書き換えると、
    存在しないファイル名を載せることになる（format_condition と同じ方針）。
    """
    if not pattern:
        return "-"
    s = str(pattern)

    m = _BRACE_LIST.match(s)
    if m:
        exts = " / ".join(f"``.{e}``" for e in m.group(1).split(","))
        return t.extensions(exts)

    m = _BRACE_ALTS.match(s)
    if m:
        # glob の [0-9] は数字 1 文字。正規表現の [0-9]+ と同じく <番号> にする
        parts = [f"``{p.replace('[0-9]', t.number_token)}``" for p in m.group(1).split(",")]
        return t.or_word.join(parts)

    if not re.search(r"[\^\$\(\)\[\]\|\?\+\\]", s):
        return f"``{s}``"

    # 否定先読み：^(?!.*\.X\.).*\.ext$ → 「ext のファイル（X を除く）」
    neg = _NEGLOOKAHEAD.match(s)
    if neg:
        # neg.end() 以降に .* が残っているので、<名前> を重ねて付けない。
        rest = _unescape(s[neg.end():], t)
        return t.excluding(rest, neg.group(1))

    alt = _ALT.match(s)
    if alt and "|" in alt.group(1) and "?" not in alt.group(1):
        # ^(A|B)$ と ^(A|B)\.suffix$ の両方がある。前者だけをここで扱う。
        parts = [f"``{_unescape(p, t)}``" for p in alt.group(1).split("|")]
        return t.or_word.join(parts)

    # ^(A|B)\.suffix$ の形。接頭辞だけが選択肢になっている。
    # 接尾辞側に括弧や | が残っている式（^(a|b)(c|d)$ など）はここで扱わない。
    # 無理に展開すると存在しないファイル名を作ってしまう。
    m2 = re.match(r"^\^\(([^()]+)\)([^()|]*)\$$", s)
    if m2 and "|" in m2.group(1) and "?" not in m2.group(1):
        suffix = _unescape(m2.group(2), t)
        parts = [f"``{_unescape(p, t)}{suffix}``" for p in m2.group(1).split("|")]
        return t.or_word.join(parts)

    if re.fullmatch(r"\^[^()|?]*\$", s):
        return f"``{_unescape(s, t)}``"

    return f"``{s}``"


def _artifacts_body(ec: dict, t=JA) -> str:
    """1 つの engine × capability の入出力ファイルの表。"""
    specs = [a for a in (ec.get("artifact_specs") or [])
             if (a.get("artifact_role") or "") not in ARTIFACT_SYSTEM_ROLES]
    if not specs:
        return t.no_artifacts

    # 利用者が読むファイルを役割（入力、主な出力など）の順で並べる。
    order = list(t.artifact_roles)

    def sort_key(a):
        role = a.get("artifact_role") or ""
        return (order.index(role) if role in order else len(order),
                str(a.get("filename_pattern") or ""))

    rows = []
    for a in sorted(specs, key=sort_key):
        rows.append([
            t.artifact_roles.get(a.get("artifact_role"), rst.escape(a.get("artifact_role"))),
            format_filename_pattern(a.get("filename_pattern"), t),
            rst.escape(t.artifact_description(
                PUBLIC_ARTIFACT_DESCRIPTIONS.get(a.get("artifact_key"), a.get("description"))
            )),
            rst.escape(a.get("format")),
        ])
    return rst.list_table(t.artifact_headers, rows, widths=[14, 34, 38, 14])


def render_artifacts_all(dump: dict, t=JA) -> str:
    """全 engine x capability の入出力ファイルを 1 ファイルにまとめる。

    params_all / results_all と同じ理由で束ねる。
    """
    engine_names = {e["code"]: e.get("name") or e["code"] for e in dump.get("engines", [])}
    cap_names = _cap_names(dump, t)

    out = [rst.header_comment(dump, SCRIPT)]
    for engine_code in dict.fromkeys(ec["engine"] for ec in dump["engine_capabilities"]):
        out.append("\n")
        out.append(rst.section(rst.escape(engine_names.get(engine_code, engine_code)), "#"))
        out.append("\n")
        for ec in dump["engine_capabilities"]:
            if ec["engine"] != engine_code:
                continue
            cap = ec["capability"]
            out.append(rst.section(rst.escape(cap_names.get(cap, cap)), "+"))
            out.append("\n")
            out.append(_artifacts_body(ec, t))
            out.append("\n")
    return "".join(out)


# --- 書き出し -------------------------------------------------------------

def drop_inactive_engines(dump: dict) -> dict:
    """active でない計算エンジンの機能とテンプレートを落とした dump を返す。

    マスタには、本番では動かないエンジン（DFT-1/2、ローカル専用の
    Quloud-Mag 高速化版 mag_fast など、simulation_engines.active=false）も
    残っている。そのまま出すと利用者が選べない計算が表に載るので、
    active なエンジンの engine_capability と、全ステップが active なエンジンで
    構成されるテンプレートだけを残す。
    """
    active = {e["code"] for e in dump.get("engines", []) if e.get("active")}
    out = dict(dump)
    out["engine_capabilities"] = [
        ec for ec in dump["engine_capabilities"] if ec["engine"] in active
    ]
    out["workflow_templates"] = [
        t for t in dump.get("workflow_templates", [])
        if all(s["engine"] in active for s in t.get("steps", []))
    ]
    return out


def generate(dump: dict, out_dir: Path, t=JA) -> list[Path]:
    """RST を書き出し、書いたファイルの一覧を返す。

    英語が欠けていれば、何も書かずに MissingEnglish を投げる（書きかけの表を残さない）。
    マスタから消えた engine_capability の RST が残ると、実在しない計算が
    マニュアルに載るので、params/ は毎回作り直す。英語版は束ねたファイルだけを作る
    （params/ の個別ファイルはどの章からも include されていない）。
    """
    files: dict[str, str] = {
        "engine_matrix.rst": render_engine_matrix(dump, t),
        "calc_list.rst": render_calc_list(dump, t),
        "params_all.rst": render_params_all(dump, t),
        "results_all.rst": render_results_all(dump, t),
        "artifacts_all.rst": render_artifacts_all(dump, t),
    }
    if t.lang == "ja":
        for ec in dump["engine_capabilities"]:
            files[f"params/{ec['engine']}_{ec['capability']}.rst"] = render_params(ec, dump, t)
    missing = sorted(getattr(t, "missing", ()))
    if missing:
        raise MissingEnglish(missing)

    out_dir.mkdir(parents=True, exist_ok=True)
    # artifacts/ は artifacts_all.rst に畳んだので、残っていたら消す。
    shutil.rmtree(out_dir / "artifacts", ignore_errors=True)
    shutil.rmtree(out_dir / "params", ignore_errors=True)
    if t.lang == "ja":
        (out_dir / "params").mkdir(parents=True)

    written: list[Path] = []
    for rel, text in files.items():
        path = out_dir / rel
        path.write_text(text, encoding="utf-8")
        written.append(path)
    return written


def artifact_description_texts(dump: dict) -> list[str]:
    """日本語版の入出力ファイルの表に出る説明文（空を除く）。英語の対訳表のキーになる。"""
    texts = set()
    for ec in dump["engine_capabilities"]:
        for a in ec.get("artifact_specs") or []:
            if (a.get("artifact_role") or "") in ARTIFACT_SYSTEM_ROLES:
                continue
            text = PUBLIC_ARTIFACT_DESCRIPTIONS.get(a.get("artifact_key"), a.get("description"))
            if text:
                texts.add(text)
    return sorted(texts)


def sync_artifact_descriptions(dump: dict, path: Path) -> tuple[int, int, int]:
    """対訳表をマスタに合わせる。新しい説明文は英訳を空にして足し、使われなくなった行は消す。

    返り値は（追加、削除、英訳が空）の件数。
    """
    existing: dict[str, str] = {}
    if path.exists():
        with path.open(encoding="utf-8", newline="") as f:
            existing = {r["description_ja"]: r.get("description_en", "") for r in csv.DictReader(f)}
    texts = artifact_description_texts(dump)
    added = sum(1 for x in texts if x not in existing)
    removed = sum(1 for x in existing if x not in set(texts))
    rows = [{"description_ja": x, "description_en": existing.get(x, "")} for x in texts]
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["description_ja", "description_en"])
        writer.writeheader()
        writer.writerows(rows)
    untranslated = sum(1 for r in rows if not r["description_en"].strip())
    return added, removed, untranslated


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dump", type=Path, default=DEFAULT_DUMP)
    parser.add_argument("--lang", choices=["ja", "en"], default="ja")
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument("--artifact-descriptions", type=Path, default=DEFAULT_ARTIFACT_EN)
    parser.add_argument("--sync-artifact-descriptions", action="store_true",
                        help="入出力ファイルの説明文の対訳表をマスタに合わせて終わる")
    args = parser.parse_args()

    if not args.dump.exists():
        print(f"dump がありません: {args.dump}\n先に make dump を実行してください。", file=sys.stderr)
        return 1

    dump = drop_inactive_engines(json.loads(args.dump.read_text(encoding="utf-8")))

    if args.sync_artifact_descriptions:
        added, removed, untranslated = sync_artifact_descriptions(dump, args.artifact_descriptions)
        print(f"{args.artifact_descriptions}: 追加 {added} / 削除 {removed} / 英訳が空 {untranslated}")
        return 0

    out = args.out or (DEFAULT_OUT if args.lang == "ja" else DEFAULT_OUT_EN)
    t = JA if args.lang == "ja" else EnTexts(load_artifact_descriptions(args.artifact_descriptions))
    try:
        written = generate(dump, out, t)
    except MissingEnglish as e:
        print(f"英語版の表に要る英語が {len(e.items)} 件無いので生成を止めた。", file=sys.stderr)
        print("マスタの *_en、tools/artifact_descriptions_en.csv、"
              "tools/table_texts.py の EN_OVERRIDES のいずれかで与える:", file=sys.stderr)
        for item in e.items:
            print(f"  {item}", file=sys.stderr)
        return 1
    print(f"generated {len(written)} files under {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
