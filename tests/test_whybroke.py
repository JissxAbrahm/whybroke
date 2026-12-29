import importlib.machinery
import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "whybroke"
loader = importlib.machinery.SourceFileLoader("whybroke", str(SCRIPT))
wb = importlib.util.module_from_spec(importlib.util.spec_from_loader("whybroke", loader))
sys.dont_write_bytecode = True
loader.exec_module(wb)


def call(*args, text=None):
    return subprocess.run([sys.executable, str(SCRIPT), *args], input=text,
                          capture_output=True, text=True)


class Tests(unittest.TestCase):
    def test_fix_files_are_valid(self):
        self.assertEqual(wb.check(), [])

    def test_each_example_finds_only_its_own_fix(self):
        fixes = wb.load()
        for name, entry in fixes.items():
            with self.subTest(name):
                self.assertEqual(len(wb.explain(entry["example"], fixes)), 1)

    def test_runs_a_command_and_keeps_its_exit_code(self):
        result = call(sys.executable, "-c", "import not_a_real_module")
        self.assertEqual(result.returncode, 1)
        self.assertIn("pip install not_a_real_module", result.stderr)

    def test_quiet_when_the_command_works(self):
        result = call(sys.executable, "-c", "print('hi')")
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "hi\n", ""))

    def test_pipe_and_unknown_error(self):
        self.assertIn("git init", call(text="fatal: not a git repository\n").stderr)
        self.assertIn("discussions/new", call(text="something odd\n").stderr)

    def test_error_text_cannot_inject_a_command(self):
        result = call(text="ModuleNotFoundError: No module named 'x; rm -rf ~'\n")
        self.assertNotIn("pip install", result.stderr)


if __name__ == "__main__":
    unittest.main()
