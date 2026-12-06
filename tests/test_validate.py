"""Tests for scripts/validate.py.

Each negative test copies the valid fixture into a temporary directory, changes one
thing, and checks that the validator reports exactly the expected kind of error.

Run from the repository root:
    python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import validate  # noqa: E402

FIXTURE = REPO / "tests" / "fixtures" / "valid"
SCHEMAS = REPO / "schemas"


class FixtureCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / "repo"
        shutil.copytree(FIXTURE, self.root)

    def tearDown(self):
        self._tmp.cleanup()

    def path(self, record_id: str) -> Path:
        return self.root / "data" / f"{record_id}.yaml"

    def edit(self, record_id: str, old: str, new: str) -> None:
        path = self.path(record_id)
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text, f"fixture text not found in {record_id}")
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def run_validator(self):
        issues, _ = validate.validate(self.root, schema_dir=SCHEMAS)
        return issues

    def assertOnly(self, code: str, fragment: str = "") -> None:
        issues = self.run_validator()
        self.assertTrue(issues, "expected at least one error")
        self.assertEqual({i.code for i in issues}, {code}, "\n".join(map(str, issues)))
        if fragment:
            self.assertTrue(
                any(fragment in i.message for i in issues),
                f"no message contains {fragment!r}:\n" + "\n".join(map(str, issues)),
            )


class ValidData(unittest.TestCase):
    def test_repository_records_and_links(self):
        issues, counts = validate.validate(REPO)
        self.assertEqual(issues, [], "\n".join(map(str, issues)))
        self.assertEqual(counts["track"], 8)

    def test_fixture_covers_every_type(self):
        issues, counts = validate.validate(FIXTURE, schema_dir=SCHEMAS)
        self.assertEqual(issues, [], "\n".join(map(str, issues)))
        self.assertTrue(all(counts[t] >= 1 for t in validate.TYPES), counts)

    def test_strict_loader_keeps_dates_as_strings_and_yes_as_text(self):
        doc = validate.yaml.load("d: 2026-01-01\nb: yes\nt: true\n", Loader=validate.StrictLoader)
        self.assertEqual(doc, {"d": "2026-01-01", "b": "yes", "t": True})


class Layout(FixtureCase):
    def test_unknown_directory(self):
        (self.root / "data" / "paper").mkdir()
        (self.root / "data" / "paper" / "x.yaml").write_text("id: paper/x\n", encoding="utf-8")
        self.assertOnly("E-LAYOUT")

    def test_id_must_match_path(self):
        self.edit("task/example-task", "id: task/example-task", "id: task/other-task")
        self.assertOnly("E-ID")

    def test_duplicate_key(self):
        self.edit("task/example-task", "state: open", "state: open\nstate: done")
        self.assertOnly("E-YAML", "duplicate key")


class Schema(FixtureCase):
    def test_missing_required_field(self):
        self.edit("task/example-task", "done_when: A Lean statement without H passes the audit.\n", "")
        self.assertOnly("E-SCHEMA", "done_when")

    def test_yes_is_not_a_boolean(self):
        self.edit("audit/example-audit", "independent: true", "independent: yes")
        self.assertOnly("E-SCHEMA", "boolean")

    def test_impossible_date(self):
        self.edit("attempt/example-attempt", '"2026-01-04"', '"2026-13-45"')
        self.assertOnly("E-SCHEMA", "date")

    def test_verified_source_needs_check_date(self):
        self.edit("source/example-paper", '  checked_on: "2026-01-02"\n', "")
        self.assertOnly("E-SCHEMA", "checked_on")

    def test_logical_edge_needs_evidence(self):
        self.edit("dependency/example-lemma-to-conjecture", "evidence:\n  - audit/example-audit\n", "")
        self.assertOnly("E-SCHEMA", "evidence")

    def test_failed_attempt_needs_reason(self):
        self.edit(
            "attempt/example-attempt",
            "failure_reason: The induction step needs H again (test fixture).\n",
            "",
        )
        self.assertOnly("E-SCHEMA", "failure_reason")

    def test_short_commit_id_is_rejected(self):
        self.edit("source/example-repo", "commit: 0123456789abcdef0123456789abcdef01234567", "commit: abc1234")
        self.assertOnly("E-SCHEMA", "does not match")

    def test_unknown_status_value(self):
        self.edit("claim/example-conjecture", "value: conjecture", "value: proved")
        self.assertOnly("E-SCHEMA")


class References(FixtureCase):
    def test_unknown_record(self):
        self.edit("task/example-task", "  - claim/example-conjecture", "  - claim/missing")
        self.assertOnly("E-REF", "claim/missing")

    def test_wrong_record_type_is_a_schema_error(self):
        self.edit("task/example-task", "  - claim/example-conjecture", "  - source/example-paper")
        self.assertOnly("E-SCHEMA")


class Sha256(FixtureCase):
    def test_sha256_commit_ids_are_accepted(self):
        long_id = "ab" * 32
        for record_id in ("formalization/example-lemma-lean", "audit/example-audit"):
            self.edit(record_id, "commit: 0123456789abcdef0123456789abcdef01234567", f"commit: {long_id}")
        self.assertEqual(self.run_validator(), [])


class Policy(FixtureCase):
    def test_kernel_checked_needs_audit(self):
        self.edit("formalization/example-lemma-lean", "        - audit/example-audit\n", "        - source/example-repo\n")
        self.assertOnly("E-POLICY", "needs an audit record")

    def test_kernel_checked_rejects_sorry(self):
        self.edit("audit/example-audit", "  - Quot.sound", "  - Quot.sound\n  - sorryAx")
        self.assertOnly("E-POLICY", "sorryAx")

    def test_kernel_checked_rejects_extra_axioms(self):
        self.edit("audit/example-audit", "  - Quot.sound", "  - Quot.sound\n  - Example.myAxiom")
        self.assertOnly("E-POLICY", "non-standard axioms")

    def test_audit_must_run_at_the_pinned_commit(self):
        self.edit("audit/example-audit", "commit: 0123456789abcdef", "commit: fedcba9876543210")
        self.assertOnly("E-POLICY", "different commit")

    def test_timeout_is_not_a_pass(self):
        self.edit("audit/example-audit", "result: pass", "result: timeout")
        self.assertOnly("E-POLICY", "not 'pass'")

    def test_contradictory_current_statuses(self):
        self.edit(
            "claim/example-conjecture",
            "      checked_by: test suite\n",
            "      checked_by: test suite\n"
            "    - value: refuted\n"
            '      as_of: "2026-01-05"\n'
            "      method: Test fixture.\n"
            "      checked_by: test suite\n"
            "      evidence:\n"
            "        - source/example-paper\n",
        )
        self.assertOnly("E-POLICY", "cannot both be current")

    def test_status_needs_evidence(self):
        self.edit(
            "claim/example-lemma",
            "      evidence:\n        - source/example-paper\n    - value: conditional-result",
            "    - value: conditional-result",
        )
        self.assertOnly("E-POLICY", "needs evidence")

    def test_until_before_as_of(self):
        self.edit("claim/example-lemma", 'until: "2026-02-01"', 'until: "2025-12-01"')
        self.assertOnly("E-POLICY", "before as_of")

    def test_logical_edge_between_claims_only(self):
        self.edit("dependency/example-lemma-to-conjecture", "to: claim/example-conjecture", "to: source/example-paper")
        self.assertOnly("E-POLICY", "connects two claims")

    def test_self_reference(self):
        self.edit("claim/example-lemma", "abc_formulation: claim/example-conjecture", "abc_formulation: claim/example-lemma")
        self.assertOnly("E-REF", "itself")


class Links(FixtureCase):
    def test_broken_relative_link(self):
        readme = self.root / "README.md"
        readme.write_text(readme.read_text(encoding="utf-8") + "\nSee [missing](data/nope.yaml).\n", encoding="utf-8")
        self.assertOnly("E-LINK", "does not exist")

    def test_link_in_code_block_is_ignored(self):
        readme = self.root / "README.md"
        readme.write_text(readme.read_text(encoding="utf-8") + "\n```\n[x](nope.md)\n```\n", encoding="utf-8")
        self.assertEqual(self.run_validator(), [])


if __name__ == "__main__":
    unittest.main()
