"""Behavioral checks for the instruction package validator."""

from pathlib import Path
import shutil
import tempfile
import unittest

from scripts.validate import ROOT, validate


class ValidatePackageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory(prefix="ai-validator-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "package"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git"))

    def test_when_package_is_complete_should_accept_selected_profiles(self) -> None:
        expected: list[str] = []

        actual = validate(self.root)

        self.assertEqual(actual, expected)

    def test_when_skill_reference_is_missing_should_report_it(self) -> None:
        path = self.root / "skills" / "plan-task" / "SKILL.md"
        path.write_text(path.read_text() + "\n`missing-policy.md`\n")
        expected = "Missing or external reference"

        actual = validate(self.root)

        self.assertTrue(any(expected in error for error in actual))

    def test_when_skill_points_outside_package_should_reject_it(self) -> None:
        path = self.root / "skills" / "plan-task" / "SKILL.md"
        external = Path(self.temporary.name) / "outside.md"
        external.write_text("---\nname: plan-task\ndescription: outside\n---\n")
        path.unlink()
        path.symlink_to(external)
        expected = "Skill escapes package"

        actual = validate(self.root)

        self.assertTrue(any(expected in error for error in actual))

    def test_when_one_instruction_exceeds_file_limit_should_report_it(self) -> None:
        path = self.root / "skills" / "plan-task" / "SKILL.md"
        path.write_text(path.read_text() + "\nextra" * 230)
        expected = "Instruction file exceeds 230 lines"

        actual = validate(self.root)

        self.assertTrue(any(expected in error for error in actual))


if __name__ == "__main__":
    unittest.main()
