"""Offline checks for the dated Track H comparison and the two README entry points."""

import re
import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from update_readme import ROOT, SOURCE, blocks, counts, current, github_readme, read_data, render


class IntegerComparison(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = read_data()
        cls.root = (ROOT / "README.md").read_text(encoding="utf-8")
        cls.github = (ROOT / ".github/README.md").read_text(encoding="utf-8")
        cls.page = (ROOT / "ABC.md").read_text(encoding="utf-8")
        cls.refs = dict(re.findall(r"^\[([\w-]+)\]: (\S+)$", cls.page, re.M))
        cls.en, cls.ja = cls.page.split("\n## 整数 abc\n")
        cls.en = cls.en.split("\n## Integer abc\n")[1]

    def test_bilingual_readmes_match_data(self):
        self.maxDiff = 1200
        self.assertEqual(self.root, render(self.root, self.data), "Run scripts/update_readme.py")
        self.assertEqual(self.github, github_readme(self.root), "Refresh .github/README.md")
        for text, prefix in [(self.root, ""), (self.github, "../")]:
            en, ja = text.split("\n## 日本語\n")
            self.assertIn(f"]({prefix}ABC.md#integer-abc)", en)
            self.assertIn(f"]({prefix}ABC.md#整数-abc)", ja)
            for part in (en, ja):
                self.assertIn("Iut.Cor312VariantHolds → _root_.ABC", part)
                self.assertIn(self.data[SOURCE]["locator"]["commit"], part)

    def test_statuses_do_not_count_versions_twice(self):
        claim = self.data["claim/iut-ism-factor-transport"]
        self.assertEqual(counts([claim], "mathematical"), {"conjecture": 1})
        rows = [{"status": {"mathematical": [
            {"value": "partial-result", "until": "2026-12-11"},
            {"value": "proof-claimed", "target_version": "v1"},
            {"value": "proof-claimed", "target_version": "v2"},
            {"value": "disputed", "target_version": "v2"},
        ]}}]
        self.assertEqual(counts(rows, "mathematical"), {"proof-claimed": 1, "disputed": 1})
        self.assertEqual(counts([{"publication": [{"value": "preprint"}] * 2}], "publication"),
                         {"preprint": 1})

    def test_same_evidence_and_formulas_in_each_language(self):
        # Check corresponding rows as well as all prose links. Reference definitions
        # are outside the Markdown link validator's inline-link grammar.
        def links(text):
            references = re.findall(r"\]\[([\w-]+)\]", text)
            self.assertTrue(set(references) <= self.refs.keys())
            return Counter(references + re.findall(r"\]\(([^)]+)\)", text))

        self.assertEqual(links(self.en), links(self.ja))
        def data_rows(part):
            in_table = False
            for line in part.splitlines():
                if line.startswith("|---"):
                    in_table = True
                elif not line.startswith("| "):
                    in_table = False
                elif in_table:
                    yield line

        for en, ja in zip(data_rows(self.en), data_rows(self.ja), strict=True):
            self.assertEqual(links(en), links(ja))
            self.assertTrue(self.refs.keys() & links(en).keys(), en)
            self.assertEqual(Counter(re.findall(r"`([^`]+)`", en)), Counter(re.findall(r"`([^`]+)`", ja)))
        for body in [self.en, self.ja]:
            for key in ("finite", "bound", "quality", "four-log", "four-stand", "tar", "iff",
                        "solution", "premise", "factor", "gap", "timeline", "axioms"):
                self.assertIn(f"][{key}]", body)

    def test_versions_link_to_the_recorded_sources(self):
        for key in ("finite", "bound", "quality", "challenge", "pdf", "scope", "effective",
                    "higher", "four", "history", "obstruction", "basic"):
            self.assertIn("/" + self.data["source/openai-math"]["locator"]["commit"] + "/", self.refs[key])
        for key in ("class", "local", "iff", "solution", "premise", "step1", "step2", "step3",
                    "factor", "gap"):
            self.assertIn("/" + self.data[SOURCE]["locator"]["commit"] + "/", self.refs[key])
        report = self.data["source/sutherland-abc-verification"]["locator"]["url"]
        for key, target in [("class", "ClassicalABC"), ("eff", "EffectiveABC"),
                            ("high", "SharpHigherABC"), ("four", "MinimalFourTermException")]:
            self.assertEqual(self.refs[key + "-log"], report + f"logs/{target}.judge.log")
            self.assertEqual(self.refs[key + "-stand"], report + f"logs/{target}.comparator-v4.34.0.log")

    def test_three_distinct_classical_targets(self):
        repo = "source/openai-math"
        for suffix, decl in [("", ""), ("-bound", ".variants.lt_constant_mul"),
                             ("-quality", ".variants.quality")]:
            f = self.data["formalization/openai-abc" + suffix]
            self.assertEqual(f["repo"], repo)
            self.assertEqual(f["commit"], self.data[repo]["locator"]["commit"])
            self.assertEqual(f["declarations"], ["OAI.NumberTheory.ABC.abc" + decl])
            self.assertIn("lean/OAI/NumberTheory/ABC/Main.lean", f["files"])
        self.assertEqual(self.data["claim/openai-abc"]["abc_formulation"], "claim/abc-finiteness")
        self.assertEqual(self.data["claim/alpoge-abc-rationals"]["abc_formulation"], "claim/abc-conjecture")

    def test_statements_archive_has_no_git_pin_or_formalization(self):
        source = self.data["source/alpoge-statements-only"]
        self.assertNotIn("commit", source["locator"])
        self.assertEqual(self.refs["tar"], source["locator"]["url"])
        digest = "8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796"
        self.assertIn(digest, str(source))
        for part in (self.en, self.ja):
            for term in (digest, "tower 3 (12*n+90)", "ε=1/(n+1)", "`sorry`"):
                self.assertIn(term, part)
        for rid, r in self.data.items():
            if rid.startswith("formalization/"):
                self.assertNotEqual(r["repo"], source["id"])
                self.assertNotEqual(r["claim"], "claim/alpoge-abc-rationals")

    def test_external_report_is_not_a_navigator_audit(self):
        report = self.data["source/sutherland-abc-verification"]
        self.assertEqual(report["kind"], "website")
        self.assertEqual(report["retrieval"]["status"], "verified")
        # Snapshot boundary. A later, genuinely independent run gets its own date.
        for rid, r in self.data.items():
            if rid.startswith("audit/"):
                self.assertGreater(r["performed_on"], "2026-12-13", rid)
                self.assertFalse(r.get("log", "").startswith(report["locator"]["url"]), rid)
        for rid, r in self.data.items():
            if rid.startswith("formalization/") and r["repo"] in (SOURCE, "source/openai-math"):
                for assertion in r["status"]["formalization"]:
                    if assertion["as_of"] <= "2026-12-13":
                        self.assertEqual(assertion["value"], "statement-formalized", rid)
        for rid in ("claim/openai-abc", "claim/alpoge-abc-rationals"):
            self.assertEqual(current(self.data[rid], "mathematical"), {"proof-claimed"})

    def test_references_do_not_create_logical_edges(self):
        new_claims = {"claim/openai-abc", "claim/alpoge-abc-rationals",
                      "claim/iut-classical-abc-iff-finiteness"}
        self.assertEqual(self.data["track/ai-formalization"]["kind"], "cross-cutting")
        self.assertTrue(new_claims <= set(self.data["track/ai-formalization"]["key_claims"]))
        for rid, r in self.data.items():
            if rid.startswith("dependency/"):
                self.assertFalse(new_claims.intersection((r["from"], r["to"])), rid)
                self.assertNotEqual({r["from"], r["to"]}, {"claim/abc-conjecture", "claim/abc-finiteness"})
        figure = blocks(self.data, False)["dependencies"]
        self.assertEqual(figure.count(" -->"), sum(k.startswith("dependency/") for k in self.data))
        self.assertEqual(figure.count(" -.->"), sum("abc_formulation" in r for r in self.data.values()))

    def test_iut_premise_is_preserved(self):
        edge = self.data["dependency/iut-variant-implies-abc-finiteness"]
        self.assertEqual((edge["from"], edge["to"], edge["kind"]),
                         ("claim/iut-cor312-variant", "claim/abc-finiteness", "conditionally-implies"))
        self.assertIn("every Iut.InitialThetaData.{0}", edge["condition"])
        for rid in (edge["from"], "claim/iut-ism-factor-transport", "claim/iut-ism-gap"):
            self.assertEqual(current(self.data[rid], "mathematical"), {"conjecture"})
        claim = self.data["claim/iut-variant-to-abc"]
        self.assertEqual(current(claim, "mathematical"), {"conditional-result"})
        self.assertIn("Iut.Cor312VariantHolds.", claim["statement"]["hypotheses"])
        for part, qualifier in ((self.en, "remains open"), (self.ja, "未解決")):
            row = next(line for line in part.splitlines() if "Iut.abc_of_cor312Variant" in line)
            self.assertIn("Iut.Cor312VariantHolds → _root_.ABC", row)
            self.assertIn(qualifier, row)
            self.assertNotIn("Iut.classicalABC_iff_abc", row)
