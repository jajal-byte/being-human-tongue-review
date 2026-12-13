import ast
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
RATING = "★★☆☆☆"


def read_entry():
    source = (ROOT / "main.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    for node in tree.body:
        if isinstance(node, ast.Assign):
            if any(isinstance(target, ast.Name) and target.id == "ENTRY" for target in node.targets):
                return ast.literal_eval(node.value)
    raise AssertionError("ENTRY constant not found")


class EntryTests(unittest.TestCase):
    def test_entry_constraints(self):
        entry = read_entry()
        self.assertTrue(1 <= len(entry) <= 180)
        self.assertLessEqual(len(entry.split()), 25)
        self.assertTrue(entry.endswith(RATING))

    def test_main_writes_exact_bytes(self):
        with tempfile.TemporaryDirectory() as output_dir:
            env = os.environ.copy()
            env["OUTPUT_DIR"] = output_dir
            subprocess.run([sys.executable, str(ROOT / "main.py")], env=env, check=True)
            actual = (Path(output_dir) / "entry.txt").read_bytes()
            self.assertEqual(actual, (read_entry() + "\n").encode("utf-8"))


if __name__ == "__main__":
    unittest.main()
