"""Check the public CLI contract with python3 -m unittest -v.

Exit 0 means the client accepted the response, 1 means rejection,
and 2 means the input could not be read or parsed.
"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CliTests(unittest.TestCase):
    def run_cli(self, content):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "user response.json"
            if content is not None:
                path.write_text(content, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(Path(__file__).with_name("breakcheck.py")), str(path)],
                capture_output=True, text=True, timeout=10,
            )

    def test_accepted(self):
        result = self.run_cli('{"id":1,"name":"Sam","status":"active"}')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "PASS")
        self.assertEqual(result.stderr, "")

    def test_rejected(self):
        result = self.run_cli('{"id":1,"status":"active"}')
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stdout.strip(), "FAIL expected string name")
        self.assertEqual(result.stderr, "")

    def test_input_errors(self):
        for content in ("{", None):
            with self.subTest(content=content):
                result = self.run_cli(content)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("error:", result.stderr)
