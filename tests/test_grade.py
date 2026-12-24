import contextlib
import csv
import io
import os
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import grade as g  # noqa: E402


def run(path):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = g.main([path])
    return code, out.getvalue()


class Grade(unittest.TestCase):
    def sheet(self, **change):
        rows = g.read(os.path.join(ROOT, "templates", "my-answers.csv"))
        for r in rows:
            r.update(grade="tested", test_date="2026-01-12", record="logs/a.txt")
        rows[6].update(change)
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, rows[0].keys())
            w.writeheader()
            w.writerows(rows)
        self.addCleanup(os.remove, f.name)
        return f.name

    def test_all_tested(self):
        self.assertEqual(run(self.sheet())[0], 0)

    def test_tested_needs_a_date_and_a_record(self):
        for change in ({"test_date": ""}, {"test_date": "soon"}, {"record": " "}, {"grade": "designed"}, {"grade": "yes"}, {"grade": ""}):
            code, text = run(self.sheet(**change))
            self.assertEqual(code, 1, change)
            self.assertIn("1 of 12 have not been tested", text)

    def test_the_empty_sheet_and_the_example_are_not_ready(self):
        self.assertIn("12 of 12 have not", run(os.path.join(ROOT, "templates", "my-answers.csv"))[1])
        code, text = run(os.path.join(ROOT, "examples", "half-done.csv"))
        self.assertEqual(code, 1)
        self.assertIn("tested: 2  designed: 4  unknown: 6", text)

    def test_a_sheet_with_a_missing_question_is_refused(self):
        path = self.sheet(n="8")
        self.assertIn("cannot read", run(path)[1])


if __name__ == "__main__":
    unittest.main()
