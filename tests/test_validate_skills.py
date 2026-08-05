from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_skills", ROOT / "scripts" / "validate_skills.py")
assert SPEC and SPEC.loader
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class RepositoryValidationTests(unittest.TestCase):
    def test_repository_is_valid(self) -> None:
        self.assertEqual([], VALIDATOR.validate_repository(ROOT))

    def test_rejects_unsupported_detector_claim(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            skill = Path(temporary) / "bad-skill"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\n"
                "name: bad-skill\n"
                "description: Use this skill for a deliberately invalid validation fixture.\n"
                "---\n\n"
                "This makes writing undetectable by any AI detector.\n",
                encoding="utf-8",
            )
            errors = VALIDATOR.validate_skill(skill)
            self.assertTrue(any("detector-evasion" in error for error in errors), errors)

    def test_rejects_missing_relative_reference(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            skill = Path(temporary) / "linked-skill"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\n"
                "name: linked-skill\n"
                "description: Use this skill for a deliberately invalid missing-link fixture.\n"
                "---\n\n"
                "Read [the missing reference](references/missing.md).\n",
                encoding="utf-8",
            )
            errors = VALIDATOR.validate_skill(skill)
            self.assertTrue(any("does not exist" in error for error in errors), errors)

    def test_accepts_standard_compatibility_frontmatter(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            skill = Path(temporary) / "network-skill"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\n"
                "name: network-skill\n"
                "description: Use this skill for a valid network-requirement fixture.\n"
                "compatibility: Requires network access to a remote model provider.\n"
                "---\n\n"
                "Follow the instructions.\n",
                encoding="utf-8",
            )
            self.assertEqual([], VALIDATOR.validate_skill(skill))

    def test_rejects_extra_frontmatter_keys(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            skill = Path(temporary) / "extra-key"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\n"
                "name: extra-key\n"
                "description: Use this skill for a deliberately invalid metadata fixture.\n"
                "version: 1\n"
                "---\n\n"
                "Follow the instructions.\n",
                encoding="utf-8",
            )
            errors = VALIDATOR.validate_skill(skill)
            self.assertTrue(any("unsupported frontmatter" in error for error in errors), errors)

    def test_rejects_overlong_compatibility(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            skill = Path(temporary) / "long-compatibility"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\n"
                "name: long-compatibility\n"
                "description: Use this skill for an invalid compatibility-length fixture.\n"
                f"compatibility: {'x' * 501}\n"
                "---\n\n"
                "Follow the instructions.\n",
                encoding="utf-8",
            )
            errors = VALIDATOR.validate_skill(skill)
            self.assertTrue(any("compatibility must be" in error for error in errors), errors)

    def test_json_loader_rejects_duplicate_keys(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "duplicate.json"
            path.write_text('{"name": "one", "name": "two"}', encoding="utf-8")
            data, errors = VALIDATOR.load_json(path)
            self.assertIsNone(data)
            self.assertTrue(any("duplicate key" in error for error in errors), errors)

    def test_evals_require_matching_skill_name(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            skill = Path(temporary) / "example-skill"
            evals = skill / "evals"
            evals.mkdir(parents=True)
            (evals / "evals.json").write_text(
                '{"skill_name":"wrong-name","evals":['
                '{"id":1,"prompt":"A realistic prompt that is long enough for validation.",'
                '"expected_output":"A clear expected output that is long enough for validation.",'
                '"assertions":["The first observable assertion passes","The second observable assertion passes"]},'
                '{"id":2,"prompt":"Another realistic prompt that is long enough for validation.",'
                '"expected_output":"Another expected output that is long enough for validation.",'
                '"assertions":["The first observable assertion passes","The second observable assertion passes"]}'
                ']}',
                encoding="utf-8",
            )
            errors = VALIDATOR.validate_evals(skill)
            self.assertTrue(any("skill_name" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
