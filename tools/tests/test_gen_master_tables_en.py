"""tools/gen_master_tables.py の英語版（--lang en）のテスト。

日本語版の出力が変わらないことは既存の test_gen_master_tables.py と、
make generate 後の git diff --exit-code source/_generated で確かめる。
"""
import csv
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import gen_master_tables as g  # noqa: E402
import table_texts as tt  # noqa: E402


def _dump():
    return {
        "generated_at": "2026-12-01T00:00:00Z", "master_synced_at": "2026-12-01T00:00:00Z",
        "engines": [{"code": "qe", "name": "Quantum ESPRESSO", "active": True}],
        "capabilities": [{"code": "scf", "name_ja": "SCF 計算", "name_en": "SCF"}],
        "workflow_templates": [{"key": "qe_scf", "capability": "scf", "enabled": True,
                                "steps": [{"step_no": 1, "engine": "qe", "capability": "scf",
                                           "role": None}]}],
        "engine_capabilities": [{
            "engine": "qe", "capability": "scf", "sort_order": 1,
            "ui_group_label_ja": "電子状態", "ui_group_label_en": "Electronic structure",
            "parameters": [
                {"key": "ecut", "param_group": "experimental", "input_type": "number",
                 "label_ja": "カットオフ", "label_en": "Cutoff", "unit": "Ry",
                 "default_value": 30, "validation_rules": {"min": 1, "max": 200, "required": True},
                 "options": [], "condition": None, "sort_order": 1},
                {"key": "spin", "param_group": "experimental", "input_type": "select",
                 "label_ja": "スピン", "label_en": "Spin", "unit": None, "default_value": "none",
                 "validation_rules": {},
                 "options": [{"value": "none", "label_ja": "なし", "label_en": "None"},
                             {"value": "collinear", "label_ja": "コリニア", "label_en": "Collinear"}],
                 "condition": None, "sort_order": 2},
                {"key": "smear", "param_group": "instrument", "input_type": "boolean",
                 "label_ja": "スメアリング", "label_en": "Smearing", "unit": None,
                 "default_value": False, "validation_rules": {}, "options": [],
                 "condition": "params.spin === 'collinear'", "sort_order": 3},
            ],
            "physical_model_parameters": [],
            "artifact_specs": [
                {"artifact_key": "scf_out", "artifact_role": "primary_output",
                 "filename_pattern": "^(scf|nscf)\\.out$", "description": "SCF の出力",
                 "format": "text"},
                {"artifact_key": "sys", "artifact_role": "system_output",
                 "filename_pattern": "sysinfo.json", "description": "", "format": "json"},
            ],
            "result_groups": [],
            "property_mappings": [
                {"key": "total_energy", "label_ja": "全エネルギー", "label_en": "Total Energy",
                 "input_type": "number", "unit": "Ry", "sort_order": 1,
                 "result_group_key": "scf", "result_group_label_ja": "SCF の結果",
                 "result_group_label_en": "SCF results", "result_group_sort_order": 1}],
        }],
    }


DESCRIPTIONS = {"SCF の出力": "SCF output"}


def _body(text: str) -> list[str]:
    """生成ヘッダのコメント行（日本語）を除いた本文の行。"""
    return [line for line in text.splitlines()
            if not (line.startswith(".. ") and "::" not in line)]


def _by_key(dump):
    ec = dump["engine_capabilities"][0]
    return {p["key"]: p for p in ec["parameters"]}


class TestEnTextsCoverage(unittest.TestCase):
    def test_en_defines_every_text_that_ja_defines(self):
        names = [n for n in dir(tt.JaTexts) if not n.startswith("_")]
        missing = [n for n in names if not hasattr(tt.EnTexts, n)]
        self.assertEqual(missing, [])

    def test_en_texts_have_no_japanese(self):
        t = tt.EnTexts({})
        for name in dir(tt.EnTexts):
            value = getattr(t, name)
            if name.startswith("_") or callable(value) or name == "missing":
                continue
            flat = repr(value)
            self.assertIsNone(tt.JAPANESE.search(flat), f"{name}: {flat}")


class TestEnFormatting(unittest.TestCase):
    def setUp(self):
        self.t = tt.EnTexts(DESCRIPTIONS)
        self.by_key = _by_key(_dump())

    def test_validation(self):
        self.assertEqual(g.format_validation({"min": 1, "max": 200, "required": True}, self.t),
                         "1 to 200, required")
        self.assertEqual(g.format_validation({"min": 0.001}, self.t), "at least 0.001")
        self.assertEqual(g.format_validation({"max": 5, "step": 1}, self.t), "at most 5, in steps of 1")

    def test_default_boolean(self):
        self.assertEqual(g.format_default(False, self.t), "Disabled")

    def test_options(self):
        opts = _dump()["engine_capabilities"][0]["parameters"][1]["options"]
        self.assertEqual(g.format_options(opts, self.t),
                         "None (``none``) / Collinear (``collinear``)")

    def test_condition_equals(self):
        self.assertEqual(g.format_condition("params.spin === 'collinear'", self.by_key, self.t),
                         '"Spin" is "Collinear"')

    def test_condition_negated_boolean(self):
        self.assertEqual(g.format_condition("params.smear !== true", self.by_key, self.t),
                         '"Smearing" is "Disabled"')

    def test_condition_not_equals_select(self):
        self.assertEqual(g.format_condition("params.spin !== 'none'", self.by_key, self.t),
                         '"Spin" is not "None"')

    def test_condition_includes(self):
        self.assertEqual(
            g.format_condition("['none', 'collinear'].includes(params.spin)", self.by_key, self.t),
            '"Spin" is one of "None", "Collinear"')

    def test_condition_negated_includes_and_conjunction(self):
        self.assertEqual(
            g.format_condition("!['none', 'collinear'].includes(params.spin) && params.smear === true",
                               self.by_key, self.t),
            '"Spin" is none of "None", "Collinear" and "Smearing" is "Enabled"')

    def test_condition_same_key_or(self):
        self.assertEqual(
            g.format_condition("params.spin === 'none' || params.spin === 'collinear'",
                               self.by_key, self.t),
            '"Spin" is one of "None", "Collinear"')

    def test_filename_pattern(self):
        self.assertEqual(g.format_filename_pattern("^(scf|nscf)\\.out$", self.t),
                         "``scf.out`` or ``nscf.out``")
        self.assertEqual(g.format_filename_pattern("*.{xsf,cube}", self.t),
                         "one of the extensions ``.xsf`` / ``.cube``")
        self.assertEqual(g.format_filename_pattern("^out_[0-9]+\\.dat$", self.t),
                         "``out_<number>.dat``")


class TestEnPick(unittest.TestCase):
    def test_missing_english_is_recorded_and_japanese_is_returned(self):
        t = tt.EnTexts({})
        self.assertEqual(t.pick({"label_ja": "カットオフ", "label_en": ""}, "label"), "カットオフ")
        self.assertIn("label: カットオフ", t.missing)

    def test_english_field_holding_japanese_counts_as_missing(self):
        # resolved_label_en は英語が無いと日本語にフォールバックする（アプリ側の実装）。
        t = tt.EnTexts({})
        t.pick({"label_ja": "結果", "label_en": "結果"}, "label")
        self.assertIn("label: 結果", t.missing)

    def test_override_by_japanese_text(self):
        t = tt.EnTexts({}, overrides={"なし": "None"})
        self.assertEqual(t.pick({"label_ja": "なし", "label_en": False}, "label"), "None")
        self.assertEqual(t.missing, set())

    def test_no_label_in_either_language_returns_none(self):
        t = tt.EnTexts({})
        self.assertIsNone(t.pick({"label_ja": False, "label_en": False}, "label"))
        self.assertEqual(t.missing, set())

    def test_artifact_description(self):
        t = tt.EnTexts(DESCRIPTIONS)
        self.assertEqual(t.artifact_description("SCF の出力"), "SCF output")
        self.assertEqual(t.artifact_description(""), "")
        self.assertEqual(t.artifact_description("未訳の説明"), "未訳の説明")
        self.assertIn("入出力ファイルの説明: 未訳の説明", t.missing)


class TestEnGenerate(unittest.TestCase):
    def test_generated_tables_have_no_japanese(self):
        with tempfile.TemporaryDirectory() as tmp:
            written = g.generate(_dump(), Path(tmp), tt.EnTexts(DESCRIPTIONS))
            names = sorted(p.name for p in written)
            self.assertEqual(names, ["artifacts_all.rst", "calc_list.rst", "engine_matrix.rst",
                                     "params_all.rst", "results_all.rst"])
            self.assertFalse((Path(tmp) / "params").exists())
            for path in written:
                for line in _body(path.read_text(encoding="utf-8")):
                    self.assertIsNone(tt.JAPANESE.search(line), f"{path.name}: {line}")

    def test_missing_english_stops_before_writing(self):
        dump = _dump()
        dump["engine_capabilities"][0]["parameters"][0]["label_en"] = ""
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            with self.assertRaises(g.MissingEnglish) as ctx:
                g.generate(dump, out, tt.EnTexts(DESCRIPTIONS))
            self.assertIn("label: カットオフ", ctx.exception.items)
            self.assertFalse(out.exists())

    def test_missing_artifact_description_stops(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(g.MissingEnglish) as ctx:
                g.generate(_dump(), Path(tmp), tt.EnTexts({}))
            self.assertIn("入出力ファイルの説明: SCF の出力", ctx.exception.items)

    def test_japanese_generation_still_writes_individual_params(self):
        with tempfile.TemporaryDirectory() as tmp:
            g.generate(_dump(), Path(tmp))
            self.assertTrue((Path(tmp) / "params" / "qe_scf.rst").exists())


class TestArtifactDescriptionSync(unittest.TestCase):
    def test_texts_skip_system_roles_and_empty(self):
        self.assertEqual(g.artifact_description_texts(_dump()), ["SCF の出力"])

    def test_sync_keeps_translations_adds_new_and_drops_stale(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "d.csv"
            with path.open("w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=["description_ja", "description_en"])
                w.writeheader()
                w.writerow({"description_ja": "古い説明", "description_en": "Old"})
            added, removed, untranslated = g.sync_artifact_descriptions(_dump(), path)
            self.assertEqual((added, removed, untranslated), (1, 1, 1))
            with path.open(encoding="utf-8", newline="") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(rows, [{"description_ja": "SCF の出力", "description_en": ""}])
            # 訳を書いて同期し直しても消えない
            with path.open("w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=["description_ja", "description_en"])
                w.writeheader()
                w.writerow({"description_ja": "SCF の出力", "description_en": "SCF output"})
            self.assertEqual(g.sync_artifact_descriptions(_dump(), path), (0, 0, 0))
            self.assertEqual(tt.load_artifact_descriptions(path), {"SCF の出力": "SCF output"})


if __name__ == "__main__":
    unittest.main()
