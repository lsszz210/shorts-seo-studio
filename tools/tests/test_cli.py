"""CLI behaviour: exit codes, formats, directory runs, and error paths."""

from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from tests.helpers import base_meta, meta_with
from shortsseo.cli import main


class CliTests(unittest.TestCase):
    def _write(self, folder: Path, name: str, payload) -> Path:
        path = folder / name
        path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        return path

    def _run(self, argv):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_ready_file_exits_0(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._write(Path(d), "ok.json", base_meta())
            code, out, _ = self._run([str(p)])
            self.assertEqual(code, 0)
            self.assertIn("[READY]", out)

    def test_needs_fix_file_exits_1(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._write(Path(d), "bad.json", meta_with(affiliate=True))
            code, out, _ = self._run([str(p)])
            self.assertEqual(code, 1)
            self.assertIn("NEEDS FIX", out)

    def test_missing_path_exits_2(self):
        code, _, err = self._run(["/nonexistent/path.json"])
        self.assertEqual(code, 2)
        self.assertIn("path not found", err)

    def test_invalid_json_exits_2(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "broken.json"
            p.write_text("{not json", encoding="utf-8")
            code, _, err = self._run([str(p)])
            self.assertEqual(code, 2)
            self.assertIn("invalid JSON", err)

    def test_unknown_platform_exits_2(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._write(Path(d), "x.json", meta_with(platform="myspace"))
            code, _, err = self._run([str(p)])
            self.assertEqual(code, 2)
            self.assertIn("platform must be one of", err)

    def test_json_format_has_summary(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._write(Path(d), "ok.json", base_meta())
            code, out, _ = self._run([str(p), "--format", "json"])
            self.assertEqual(code, 0)
            data = json.loads(out)
            self.assertEqual(data["summary"]["files"], 1)
            self.assertEqual(data["summary"]["ready"], 1)

    def test_markdown_format_has_headings(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._write(Path(d), "ok.json", base_meta())
            code, out, _ = self._run([str(p), "--format", "markdown"])
            self.assertEqual(code, 0)
            self.assertIn("# Shorts SEO Audit", out)
            self.assertIn("| Part | Earned | Possible |", out)

    def test_directory_run_scans_all_json(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            self._write(folder, "a.json", base_meta())
            self._write(folder, "b.json", meta_with(affiliate=True))
            (folder / "notes.txt").write_text("ignore me", encoding="utf-8")
            code, out, _ = self._run([str(folder), "--format", "json"])
            self.assertEqual(code, 1)
            data = json.loads(out)
            self.assertEqual(data["summary"]["files"], 2)
            self.assertEqual(data["summary"]["needs_fix"], 1)

    def test_out_writes_file(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._write(Path(d), "ok.json", base_meta())
            target = Path(d) / "audit.md"
            code, out, _ = self._run([str(p), "--format", "markdown", "--out", str(target)])
            self.assertEqual(code, 0)
            self.assertIn("wrote", out)
            self.assertIn("Shorts SEO Audit", target.read_text(encoding="utf-8"))

    def test_hidden_folders_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            self._write(folder, "a.json", base_meta())
            hidden = folder / ".hidden"
            hidden.mkdir()
            self._write(hidden, "secret.json", meta_with(affiliate=True))
            code, out, _ = self._run([str(folder), "--format", "json"])
            self.assertEqual(code, 0)
            self.assertEqual(json.loads(out)["summary"]["files"], 1)

    def test_strict_flag_blocks_medium(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._write(Path(d), "ai.json", meta_with(aiGenerated=True))
            code, _, _ = self._run([str(p)])
            self.assertEqual(code, 0)
            code, _, _ = self._run([str(p), "--strict"])
            self.assertEqual(code, 1)

    def test_non_json_suffix_exits_2(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "note.md"
            p.write_text("hi", encoding="utf-8")
            code, _, err = self._run([str(p)])
            self.assertEqual(code, 2)
            self.assertIn("not a .json file", err)


if __name__ == "__main__":
    unittest.main()
