"""Repository-local native skill discovery copies cannot drift from portable source."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
NAMES = ("design-principles", "project-goals", "empirical-research")

class NativeDiscoveryCopies(unittest.TestCase):
    def test_native_copies_match_portable_source(self):
        for name in NAMES:
            source = ROOT / "decision-pilot" / "skills" / name / "SKILL.md"
            for native in (".agents", ".claude"):
                target = ROOT / native / "skills" / name / "SKILL.md"
                with self.subTest(name=name, native=native):
                    self.assertFalse(target.is_symlink())
                    self.assertEqual(source.read_bytes(), target.read_bytes())

    def test_native_skill_names_unique(self):
        for native in (".agents", ".claude"):
            for name in NAMES:
                with self.subTest(name=name, native=native):
                    target = ROOT / native / "skills" / name / "SKILL.md"
                    self.assertIn(f"\nname: {name}\n", target.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
