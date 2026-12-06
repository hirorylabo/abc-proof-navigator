"""Exercise the import against a real temporary Git snapshot and curated source records."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import import_iut_registry as registry
from validate import StrictLoader, load_validators


class RegistryImport(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.validator = load_validators(ROOT / "schemas")["source"]

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.sources = self.root / "sources"
        self.sources.mkdir()
        self.tsv = self.root / registry.REGISTRY
        self.tsv.parent.mkdir()
        self.row = dict(zip(registry.COLUMNS, ["example/Some_Repo", "main", "b" * 40, "2026-12-02",
                            "MIT", "v4.32.0", "standalone", "watch", "IND2,P5"]))
        self.git("init", "-q")
        self.tsv.write_text("# provenance fixture\n" + "\t".join(registry.COLUMNS)
                            + "\n\n# repositories\n" + "\t".join(self.row.values()) + "\n")
        self.git("add", registry.REGISTRY)
        self.git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                 "-c", "commit.gpgSign=false", "commit", "-qm", "registry fixture")
        self.commit = self.git("rev-parse", "HEAD")

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args], text=True).strip()

    def changes(self, rows=None):
        if rows is None:
            rows = registry.read_rows(self.root, self.commit)
        return registry.source_changes(self.sources, rows, self.commit, self.validator)[0]

    def test_read_committed_registry_after_worktree_edit(self):
        self.tsv.write_text("uncommitted change\n")
        changes = self.changes()
        path = self.sources / "example-some-repo.yaml"
        data = yaml.load(changes[path], Loader=StrictLoader)
        self.assertEqual(data["registry"]["line"], 5)
        self.assertEqual(data["registry"]["commit"], self.commit)
        self.assertEqual(data["registry"]["checked_sha"], self.row["checked_sha"])
        self.assertEqual(data["registry"]["topics"], ["IND2", "P5"])
        self.assertEqual(data["retrieval"], {"status": "unverified"})
        path.write_text(changes[path])
        self.assertFalse(self.changes())

    def test_existing_repo_keeps_curated_id_verification_and_notes(self):
        name = self.sources / "hand-curated.yaml"
        doc = yaml.load(next(iter(self.changes().values())), Loader=StrictLoader)
        del doc["registry"]
        doc.update(id="source/hand-curated", notes="Retain this independent assessment.")
        doc["locator"]["repo"] = doc["locator"]["repo"].upper()
        doc["retrieval"] = {"status": "verified", "checked_on": "2026-12-01", "checked_by": "reviewer"}
        name.write_text(registry.dump(doc))
        changes = self.changes()
        self.assertEqual(set(changes), {name})
        after = yaml.load(changes[name], Loader=StrictLoader)
        provenance = after.pop("registry")
        self.assertEqual(provenance["reuse"], "watch")
        self.assertEqual(after, doc)
        name.write_text(changes[name])
        other = self.changes([(5, {**self.row, "reuse": "cite"})])
        revised = yaml.load(other[name], Loader=StrictLoader)
        self.assertEqual(revised.pop("registry")["reuse"], "cite")
        self.assertEqual(revised, doc)

    def test_duplicate_repo_and_slug_collision_are_rejected(self):
        for repo in ["EXAMPLE/some_repo", "example/some-repo"]:
            with self.subTest(repo=repo), self.assertRaises(ValueError):
                self.changes([(5, self.row), (6, {**self.row, "repo": repo})])
        self.assertFalse(list(self.sources.iterdir()))

    def test_invalid_sha_and_malformed_late_row_are_rejected(self):
        with self.assertRaises(ValueError):
            self.changes([(5, self.row), (6, {**self.row, "repo": "example/other", "checked_sha": "main"})])
        for ref in ["HEAD", self.git("rev-parse", "HEAD:" + registry.REGISTRY)]:
            with self.subTest(ref=ref), self.assertRaises(ValueError):
                list(registry.read_rows(self.root, ref))
        self.assertFalse(list(self.sources.iterdir()))

    def test_private_coordinate_requires_repository_and_full_pin(self):
        doc = yaml.load(next(iter(self.changes().values())), Loader=StrictLoader)
        doc["locator"] = {"repo": "example/private", "commit": self.commit}
        self.assertTrue(self.validator.is_valid(doc))
        self.assertFalse(self.validator.is_valid({**doc, "kind": "paper"}))
        self.assertFalse(self.validator.is_valid({**doc, "locator": {"repo": "example/private"}}))

    def test_schema_rejects_incomplete_registry_provenance(self):
        doc = yaml.load(next(iter(self.changes().values())), Loader=StrictLoader)
        del doc["registry"]["license"]
        self.assertFalse(self.validator.is_valid(doc))


if __name__ == "__main__":
    unittest.main()
