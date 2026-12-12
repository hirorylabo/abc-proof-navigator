"""Test cross-project consistency without a Lean installation or network."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from check_iut_snapshot import SOURCE, check_references


class IutReferences(unittest.TestCase):
    def setUp(self):
        self.pin = "a" * 40
        self.files = {
            "lean-toolchain": "tool\n",
            "lake-manifest.json": '{"packages":[{"name":"mathlib","rev":"rev"}]}',
            "Example.lean": "theorem N.x : True := trivial\ndef y : Prop := True\n",
        }
        self.record = dict(repo=SOURCE, commit=self.pin, toolchain="tool",
                           library_pins={"mathlib": "rev"}, files=["Example.lean"],
                           declarations=["N.x", "y"])
        self.records = {
            "track/iut": {"provenance": "IUT at " + self.pin},
            "formalization/example": self.record,
            "formalization/other": {"repo": "source/other"},
            "attempt/old": {"verification": [SOURCE], "reproduce": "At " + self.pin},
        }

    def run_check(self):
        return check_references(self.records, self.pin, self.files.__getitem__)

    def test_qualified_and_unqualified(self):
        self.assertEqual(self.run_check(), (2, 1))

    def test_old_pin(self):
        self.record["commit"] = "b" * 40
        with self.assertRaisesRegex(ValueError, "different IUT commit"):
            self.run_check()

    def test_old_attempt(self):
        self.records["attempt/old"]["reproduce"] = "old"
        with self.assertRaisesRegex(ValueError, "attempt/old"):
            self.run_check()

    def test_toolchain_mismatch(self):
        self.files["lean-toolchain"] = "other"
        with self.assertRaisesRegex(ValueError, "toolchain"):
            self.run_check()

    def test_missing_mathlib(self):
        self.record["library_pins"] = {}
        with self.assertRaisesRegex(ValueError, "library pins"):
            self.run_check()

    def test_partial_spelling_is_insufficient(self):
        self.files["Example.lean"] = "theorem N.xyz : True := trivial\n"
        with self.assertRaisesRegex(ValueError, "spelling missing"):
            self.run_check()
