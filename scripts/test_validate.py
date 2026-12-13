"""Behavioral checks for the instruction package validator."""

from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from scripts.validate import ROOT, SKILLS, profile_paths, validate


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

    def test_when_new_skill_is_missing_should_report_catalog_mismatch(self) -> None:
        shutil.rmtree(self.root / "skills" / "validate-deterministic-persistence")

        actual = validate(self.root)

        self.assertTrue(any("Skill catalog mismatch" in error for error in actual))

    def test_when_unlisted_skill_exists_should_report_catalog_mismatch(self) -> None:
        (self.root / "skills" / "unlisted-skill").mkdir()

        actual = validate(self.root)

        self.assertTrue(any("Skill catalog mismatch" in error for error in actual))

    def test_when_new_skill_metadata_is_invalid_should_reject_it(self) -> None:
        path = self.root / "skills" / "implement-architecture-rule" / "SKILL.md"
        path.write_text(path.read_text().replace("name: implement-architecture-rule", "name: wrong"))

        actual = validate(self.root)

        self.assertTrue(any("Invalid skill metadata" in error for error in actual))

    def test_when_risk_profile_selected_should_include_relevant_indexes_only(self) -> None:
        paths = {path.relative_to(self.root).as_posix() for path in profile_paths(self.root, "validate-transactional-consistency")}

        self.assertIn("backend_arch.md", paths)
        self.assertIn("testing.md", paths)
        self.assertNotIn("frontend_arch.md", paths)

    def test_when_profile_exceeds_budget_should_report_it(self) -> None:
        path = self.root / "review.md"
        path.write_text(path.read_text() + " extra" * 8000)

        actual = validate(self.root)

        self.assertTrue(any("Selected profile exceeds budget" in error for error in actual))

    def test_when_installed_twice_should_preserve_all_skill_links_and_conflict(self) -> None:
        target = Path(self.temporary.name) / "installed"
        command = ["bash", str(self.root / "scripts" / "install.sh"), str(target)]

        first = subprocess.run(command, capture_output=True, text=True, check=False)
        second = subprocess.run(command, capture_output=True, text=True, check=False)
        links = {path.name for path in target.iterdir() if path.is_symlink() and path.resolve().is_relative_to(self.root.resolve())}
        (target / "plan-task").unlink()
        (target / "plan-task").write_text("existing")
        conflict = subprocess.run(command, capture_output=True, text=True, check=False)

        self.assertEqual(first.returncode, 0)
        self.assertEqual(second.returncode, 0)
        self.assertEqual(links, SKILLS)
        self.assertNotEqual(conflict.returncode, 0)
        self.assertEqual((target / "plan-task").read_text(), "existing")


if __name__ == "__main__":
    unittest.main()
