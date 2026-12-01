"""生成表の文言を言語ごとに持つ。

gen_master_tables.py の表の見出し・型名・表示条件の言い回しなど、マスタに無い文言を
ここに置く。**日本語版（JaTexts）の文言は Ver.7.0.3 までの生成表と 1 文字も変えない**
（make generate の後に git diff --exit-code source/_generated が通ること）。

英語版（EnTexts）はマスタの *_en を使う。英語が無い項目は missing に記録し、
生成器が書き出す前にまとめて止める。画面（useLocalizedText）は英語が無ければ
日本語を出すが、英語版の表に日本語を静かに混ぜないため、それには倣わない。
英語を与えるときは、日本語の文をキーにした上書き（EN_OVERRIDES）に書く。

EnTexts は JaTexts を継承しない。継承すると、英語版に書き忘れた文言が日本語のまま出る。
両者が同じ名前を持つことはテストで確かめる。
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

JAPANESE = re.compile(r"[぀-ヿ㐀-䶿一-鿿！-｠]")

# 英語が無い（または英語の欄が日本語の）ものに与える英語。キーは日本語の文。
# 2026-12-01 の dump のパラメータ選択肢で該当するのは QE q2r の zasr の「なし」だけ（label_en が空。
# 画面は英語でも「なし」を出す）。OpenMX の openmx_ncspin の値 False は label_ja も空で、
# 日英とも値の "False" が出るので、ここには要らない。
EN_OVERRIDES: dict[str, str] = {
    "なし": "None",
}


def load_artifact_descriptions(path: Path) -> dict[str, str]:
    """入出力ファイルの説明文の対訳表を読む。英訳が空の行は持たない。"""
    if not path.exists():
        return {}
    with path.open(encoding="utf-8", newline="") as f:
        return {row["description_ja"]: row["description_en"].strip()
                for row in csv.DictReader(f) if row.get("description_en", "").strip()}


class JaTexts:
    lang = "ja"
    enabled = "有効"
    disabled = "無効"
    other = "その他"
    number_token = "<番号>"
    name_token = "<名前>"
    or_word = " または "
    required = "必須"
    list_sep = "、"

    input_types = {
        "integer": "整数",
        "number": "数値",
        "scientific": "数値（指数表記）",
        "select": "選択",
        "boolean": "有効・無効",
        "file": "ファイル",
        "string": "文字列",
        "text": "文字列",
        "textarea": "文字列（複数行）",
        "flare_job": "ジョブ選択",
        "kpath": "経路の指定",
        "kkr_occupancy": "表（サイト占有率）",
        "lammps_temperature_schedule": "表（温度スケジュール）",
        # GROMACS の分子種ごとの正味電荷（Ver.7.0.2）。画面は「分子式」「正味電荷」の行を足していく表
        "species_charges": "表（分子式・正味電荷）",
    }
    param_headers = ["項目名", "キー", "型", "単位", "既定値", "範囲・制約", "選択肢", "表示条件"]
    # 「ジョブ作成」フォームが項目をまとめる見出し。文言は画面のロケール由来で、マスタに無い。
    physical_group = "物理モデル"
    param_groups = {"experimental": "実験パラメータ", "instrument": "装置パラメータ"}
    engine_matrix_headers = ["計算エンジン", "エンジンコード", "機能", "機能コード", "区分"]
    calc_list_headers = ["計算ソフト", "計算機能", "機能コード", "実行されるステップ"]
    result_headers = ["項目名", "キー", "型", "単位"]
    artifact_headers = ["役割", "ファイル", "内容", "形式"]
    artifact_roles = {
        "input": "入力",
        "primary_output": "主な出力",
        "aux_output": "補助出力",
        "trajectory": "トラジェクトリ",
        "structure": "構造",
        "log": "ログ",
    }
    no_params = "この計算には、「ジョブ作成」で入力する項目はありません。\n"
    no_results = "この計算には、数値の一覧として表示される結果の登録はありません。\n"
    no_artifacts = "この計算には、Quloud が登録する入出力ファイルはありません。\n"
    # 入力項目の表の直前に添える注記（engine, capability）→ RST。
    # 生成物は手で編集しないので、章から注意事項へ誘導したい場合はここに書く。
    params_notes = {
        ("qe", "xspectra"): (
            "※ XSpectra につきましては、:doc:`specifications` の章の"
            "「Quantum ESPRESSO に関する注意事項」もご覧ください。\n"
        ),
    }

    def pick(self, obj: dict, base: str):
        return obj.get(f"{base}_ja") or obj.get(f"{base}_en")

    def artifact_description(self, text):
        return text

    def range_both(self, lo, hi):
        return f"{lo} 以上 {hi} 以下"

    def range_min(self, lo):
        return f"{lo} 以上"

    def range_max(self, hi):
        return f"{hi} 以下"

    def step(self, s):
        return f"刻み {s}"

    def option(self, label, value):
        return f"{label}（``{value}``）"

    def equals(self, key, value):
        return f"「{key}」が「{value}」"

    def not_equals(self, key, value):
        return f"「{key}」が「{value}」以外"

    def choice(self, key, labels, negated):
        quoted = "・".join(f"「{v}」" for v in labels)
        if len(labels) == 1:
            suffix = "以外" if negated else ""
        else:
            suffix = "のいずれでもない" if negated else "のいずれか"
        return f"「{key}」が{quoted}{suffix}"

    def finish(self, clauses):
        ending = "とき" if clauses[-1].endswith("のいずれでもない") else "のとき"
        return "、かつ".join(clauses) + ending

    def extensions(self, exts):
        return f"拡張子が {exts} のいずれか"

    def excluding(self, rest, infix):
        return f"``{rest}``（``.{infix}.`` を含むものを除く）"


class EnTexts:
    lang = "en"
    enabled = "Enabled"
    disabled = "Disabled"
    other = "Other"
    number_token = "<number>"
    name_token = "<name>"
    or_word = " or "
    required = "required"
    list_sep = ", "

    input_types = {
        "integer": "Integer",
        "number": "Number",
        "scientific": "Number (exponential notation)",
        "select": "Selection",
        "boolean": "Enabled / Disabled",
        "file": "File",
        "string": "Text",
        "text": "Text",
        "textarea": "Text (multiple lines)",
        "flare_job": "Job selection",
        "kpath": "Path specification",
        "kkr_occupancy": "Table (site occupancy)",
        "lammps_temperature_schedule": "Table (temperature schedule)",
        "species_charges": "Table (molecular formula and net charge)",
    }
    param_headers = ["Name", "Key", "Type", "Unit", "Default", "Range / constraints", "Options",
                     "Shown when"]
    # Ver.7.0.3 の英語版「Create Job」フォームの見出しに合わせる。
    physical_group = "Physical Model"
    param_groups = {"experimental": "Experimental Parameters", "instrument": "Instrument Parameters"}
    engine_matrix_headers = ["Engine", "Engine code", "Capability", "Capability code", "Category"]
    calc_list_headers = ["Software", "Calculation", "Capability code", "Steps run"]
    result_headers = ["Name", "Key", "Type", "Unit"]
    artifact_headers = ["Role", "File", "Contents", "Format"]
    artifact_roles = {
        "input": "Input",
        "primary_output": "Main output",
        "aux_output": "Auxiliary output",
        "trajectory": "Trajectory",
        "structure": "Structure",
        "log": "Log",
    }
    no_params = 'This calculation has no items to enter in "Create Job".\n'
    no_results = "This calculation registers no results shown as a list of values.\n"
    no_artifacts = "Quloud registers no input or output files for this calculation.\n"
    params_notes = {
        ("qe", "xspectra"): (
            "For XSpectra, also see the notes on Quantum ESPRESSO in :doc:`specifications`.\n"
        ),
    }

    def __init__(self, descriptions: dict[str, str], overrides: dict[str, str] | None = None):
        self.descriptions = descriptions
        self.overrides = EN_OVERRIDES if overrides is None else overrides
        self.missing: set[str] = set()

    def pick(self, obj: dict, base: str):
        en = obj.get(f"{base}_en")
        if en and not JAPANESE.search(str(en)):
            return en
        ja = obj.get(f"{base}_ja") or (en if en else None)
        if not ja:
            return None
        if ja in self.overrides:
            return self.overrides[ja]
        self.missing.add(f"{base}: {ja}")
        return ja

    def artifact_description(self, text):
        if not text:
            return text
        en = self.descriptions.get(text)
        if en and not JAPANESE.search(en):
            return en
        self.missing.add(f"入出力ファイルの説明: {text}")
        return text

    def range_both(self, lo, hi):
        return f"{lo} to {hi}"

    def range_min(self, lo):
        return f"at least {lo}"

    def range_max(self, hi):
        return f"at most {hi}"

    def step(self, s):
        return f"in steps of {s}"

    def option(self, label, value):
        return f"{label} (``{value}``)"

    def equals(self, key, value):
        return f'"{key}" is "{value}"'

    def not_equals(self, key, value):
        return f'"{key}" is not "{value}"'

    def choice(self, key, labels, negated):
        quoted = ", ".join(f'"{v}"' for v in labels)
        if len(labels) == 1:
            return f'"{key}" is not {quoted}' if negated else f'"{key}" is {quoted}'
        return f'"{key}" is {"none" if negated else "one"} of {quoted}'

    def finish(self, clauses):
        return " and ".join(clauses)

    def extensions(self, exts):
        return f"one of the extensions {exts}"

    def excluding(self, rest, infix):
        return f"``{rest}`` (excluding names that contain ``.{infix}.``)"


JA = JaTexts()
