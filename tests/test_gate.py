import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "household-name-lock" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "household-name-lock" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_household_name_lock", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'names': ['Ada Lopez', 'Ben Lopez', 'Cam Lopez'],
 'records': 'Household 2025 includes Ada Lopez, Ben Lopez, and Cam Lopez.',
 'draft': 'The 2025 household is Ada Lopez and Ben Lopez.',
 'gaps': []}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("gap" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
