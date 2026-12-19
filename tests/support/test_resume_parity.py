"""Never resume a different executable or accept a relabelled failed run."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest

from resume_parity import validate_result


class ResultTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name).resolve()
        self.report = root / "results.json"
        self.source = root / "example.uxb"
        self.args = SimpleNamespace(compiler=root / "compiler", exe=root / "uxb.exe")
        self.record = {"tools": {str(self.args.compiler): "wrapper", str(self.args.exe): "exe"},
                       "inputs": {self.source.name: "source"}}
        self.data = {
            "compilerExecutable": {"path": str(self.args.exe), "sha256": "exe"},
            "compilerSha256": "wrapper", "passed": 6, "failed": 0,
            "cases": [{"source": str(self.source), "sourceSha256": "source",
                       "engine": engine, "passed": True}
                      for engine in ("AST", "MIR", "AST-x64", "MIR-x64", "JS", "WASM")],
        }

    def result(self):
        self.report.write_text(json.dumps(self.data))
        return validate_result(self.report, self.source, self.record, self.args)

    def test_wrapper_unchanged_exe_changed(self):
        self.assertFalse(self.result())
        self.data["compilerExecutable"]["sha256"] = "different"
        with self.assertRaises(ValueError):
            self.result()

    def test_failure_is_preserved(self):
        self.data["cases"][0]["passed"] = False
        with self.assertRaises(ValueError):
            self.result()
        self.data.update(passed=5, failed=1)
        self.assertTrue(self.result())

    def test_duplicate_engine(self):
        self.data["cases"][0]["engine"] = "JS"
        with self.assertRaises(ValueError):
            self.result()


if __name__ == "__main__":
    unittest.main()
