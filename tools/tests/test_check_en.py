"""tools/check_en.py のテスト。"""
import csv
import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import check_en as c  # noqa: E402

JA = """.. _job-section:

==============================
計算 Job の登録
==============================

.. note::

   本章は Quloud Ver.7.0.3 を対象としています。記載内容の確認日は 2026 年 12 月 1 日です。

------------------------------
手順
------------------------------

.. figure:: images/v70/calculation_a.png
   :alt: 画面

   キャプション

.. include:: _generated/params_all.rst
"""

EN = """.. _job-section:

==============================
Creating calculation Jobs
==============================

.. note::

   This chapter covers Quloud Ver.7.0.3 (checked on
   December 1, 2026).

------------------------------
Steps
------------------------------

.. figure:: images/v70/calculation_a.png
   :alt: Screen

   Caption

.. include:: _generated/params_all.rst
"""


class TestStructure(unittest.TestCase):
    def test_parses_headings_figures_includes_labels_and_note(self):
        s = c.structure(JA, "ja")
        self.assertEqual(s.headings, ["=", "-"])
        self.assertEqual(s.figures, ["calculation_a.png"])
        self.assertEqual(s.includes, ["_generated/params_all.rst"])
        self.assertEqual(s.labels, ["job-section"])
        self.assertEqual(s.note, ("7.0.3", 2026, 12, 1))

    def test_english_note_may_wrap(self):
        self.assertEqual(c.structure(EN, "en").note, ("7.0.3", 2026, 12, 1))

    def test_same_structure_has_no_problems(self):
        self.assertEqual(c.compare(c.structure(JA, "ja"), c.structure(EN, "en")), [])

    def test_missing_figure_is_reported(self):
        en = EN.replace(".. figure:: images/v70/calculation_a.png", "")
        problems = c.compare(c.structure(JA, "ja"), c.structure(en, "en"))
        self.assertTrue(any("図" in p for p in problems))

    def test_heading_level_difference_is_reported(self):
        en = EN.replace("------------------------------\nSteps\n------------------------------",
                        "##############################\nSteps\n##############################")
        problems = c.compare(c.structure(JA, "ja"), c.structure(en, "en"))
        self.assertTrue(any("見出し" in p for p in problems))

    def test_note_difference_is_reported(self):
        en = EN.replace("December 1, 2026", "November 4, 2026")
        problems = c.compare(c.structure(JA, "ja"), c.structure(en, "en"))
        self.assertTrue(any("版数" in p for p in problems))

    def test_missing_label_is_reported(self):
        en = EN.replace(".. _job-section:\n", "")
        problems = c.compare(c.structure(JA, "ja"), c.structure(en, "en"))
        self.assertTrue(any("ラベル" in p for p in problems))


class RepoTestBase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        root = Path(self._tmp.name)
        (root / "source").mkdir()
        (root / "en" / "source").mkdir(parents=True)
        (root / "meta").mkdir()
        index = "Index\n=====\n\n.. toctree::\n  :numbered:\n\n  source/calculation\n"
        (root / "index.rst").write_text(index, encoding="utf-8")
        (root / "en" / "index.rst").write_text(index, encoding="utf-8")
        (root / "source" / "calculation.rst").write_text(JA, encoding="utf-8")
        (root / "en" / "source" / "calculation.rst").write_text(EN, encoding="utf-8")
        self.root = root
        self._patches = [
            mock.patch.object(c, "JA_INDEX", root / "index.rst"),
            mock.patch.object(c, "EN_INDEX", root / "en" / "index.rst"),
            mock.patch.object(c, "JA_DIR", root / "source"),
            mock.patch.object(c, "EN_DIR", root / "en" / "source"),
            mock.patch.object(c, "SYNC_CSV", root / "meta" / "en_sync.csv"),
            mock.patch.object(c, "OMISSIONS_CSV", root / "meta" / "omissions.csv"),
        ]
        for p in self._patches:
            p.start()

    def tearDown(self):
        for p in self._patches:
            p.stop()
        self._tmp.cleanup()


class TestCheckAndMark(RepoTestBase):
    def test_untranslated_chapters_fail(self):
        self.assertEqual(c.check(), 1)

    def test_marked_chapters_pass(self):
        self.assertEqual(c.mark(["index", "calculation"]), 0)
        self.assertEqual(c.check(), 0)

    def test_changed_japanese_chapter_is_stale(self):
        c.mark(["index", "calculation"])
        ja = self.root / "source" / "calculation.rst"
        ja.write_text(JA + "\n追記。\n", encoding="utf-8")
        self.assertEqual(c.check(), 1)
        self.assertEqual(c.check(only=["index"]), 0)

    def test_mark_rejects_unknown_chapter(self):
        self.assertEqual(c.mark(["nope"]), 2)

    def test_toctree_difference_fails(self):
        c.mark(["index", "calculation"])
        (self.root / "en" / "index.rst").write_text("Index\n=====\n", encoding="utf-8")
        self.assertEqual(c.check(), 1)


class TestFigureOmissions(RepoTestBase):
    def write_omissions(self, *figures):
        with c.OMISSIONS_CSV.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["章", "画像", "理由"])
            writer.writerows(("calculation", figure, "本文で説明する") for figure in figures)

    def add_japanese_figures(self, *figures):
        with (c.JA_DIR / "calculation.rst").open("a", encoding="utf-8") as f:
            for figure in figures:
                f.write(f"\n.. figure:: images/v70/{figure}\n")

    def test_declared_omissions_pass_after_mark(self):
        self.add_japanese_figures("detail.png", "example.png")
        self.write_omissions("detail.png", "example.png")
        self.assertEqual(c.mark(["index", "calculation"]), 0)
        self.assertEqual(c.check(), 0)

    def test_undeclared_omission_fails(self):
        self.add_japanese_figures("detail.png")
        c.mark(["index", "calculation"])
        self.assertEqual(c.check(), 1)

    def test_omitted_figure_still_in_english_is_reported(self):
        self.write_omissions("calculation_a.png")
        c.mark(["index", "calculation"])
        with redirect_stderr(io.StringIO()) as errors:
            self.assertEqual(c.check(), 1)
        self.assertIn("calculation: 英語版で外すと台帳にある図が残っている: ['calculation_a.png']",
                      errors.getvalue())

    def test_omitted_figure_missing_from_japanese_is_reported(self):
        self.write_omissions("unknown.png")
        c.mark(["index", "calculation"])
        with redirect_stderr(io.StringIO()) as errors:
            self.assertEqual(c.check(), 1)
        self.assertIn("calculation: 英語版で外すと台帳にある図が日本語版に無い: ['unknown.png']",
                      errors.getvalue())


class TestHtmlLeaks(unittest.TestCase):
    def test_running_label_is_allowed_as_a_whole_word(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "files.html").write_text('<p>"実行中" (running)</p>', encoding="utf-8")
            (d / "other.html").write_text("<p>実行中です</p>", encoding="utf-8")
            self.assertEqual(c.html_leaks(d), [("other.html", ["実行中です"])])

    def test_cjk_punctuation_in_english_text_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "files.html").write_text("<p>Monte Carlo、Micro-Magnetic</p>", encoding="utf-8")
            self.assertEqual(c.html_leaks(d), [("files.html", ["、"])])

    def test_japanese_outside_allowed_words_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "source").mkdir()
            (d / "source" / "a.html").write_text(
                '<html><body><a hreflang="ja">日本語</a><p>Hello</p>'
                '<img alt="画面の説明"><script>var x="漢字";</script></body></html>', encoding="utf-8")
            (d / "source" / "b.html").write_text("<p>OK</p>", encoding="utf-8")
            (d / "search.html").write_text("<p>検索</p>", encoding="utf-8")
            leaks = c.html_leaks(d)
            self.assertEqual(leaks, [("source/a.html", ["画面の説明"])])


if __name__ == "__main__":
    unittest.main()
