# Research policy

This policy applies to every record, document, pull request and report in this repository.
It follows section 4 of the [master plan](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md) and the project's
own rules, which take precedence where the two differ ([PROJECT_CONTEXT.md](PROJECT_CONTEXT.md)).
The validator enforces the parts that can be checked mechanically (section 5).

## 1. Principles

- Do not select evidence to support or oppose any theory. No route is assumed correct or
  incorrect; claims are judged by mathematics and sources.
- Keep apart: a claim of proof, a peer-reviewed paper, an established theorem, and independent
  mathematical confirmation.
- Keep apart: a Lean build that succeeds, a proof term the kernel accepts, and a formal statement
  that means the same as the source statement.
- Look for what can make a formal result weaker than it looks: conditional proofs, unproved
  hypotheses, custom axioms, `sorryAx`, weakened statements, and vacuous or trivialized objects.
- Evaluate mathematics and sources, never persons. No researcher rankings.
- Record a critique against the version it addresses; do not carry it over to a revision
  automatically.
- Record failures, counterexamples, retractions, corrections and failed builds.
- Do not publish success probabilities, percentages of completion or similar numbers without a
  basis.

## 2. Wording

- Do not write that IUT, Corollary 3.12 or the abc conjecture is proved, correct, first or the
  only one (in Japanese: 証明, 正しい, 初, 唯一), in documents, records, commit messages or pull
  requests. Say what was checked instead: "Lean accepts `X` under the hypotheses `Y`", or
  "the author states ... in [source, version]".
- A claim attributed to an author is reported as theirs, with the source and version.
- For each formal definition, say whether it follows the source or is a modelling choice
  (`correspondence` in formalization records).
- Self-reports are not evidence: docstrings, pull request descriptions, status pages, reports of
  other sessions or agents, and the README of an external project. They can point to evidence; a
  record cites the evidence itself.
- External links are unverified until someone opens them. A source record says who checked it,
  when and how (`retrieval`).

## 3. Status model

A status is never a single global label. Each record type carries the axes that apply to it,
and each axis is a list of dated assertions, so that concurrent values (for example
`proof-claimed` and `disputed`) and history (`until`) are both kept.

| Axis | Where | Values |
|---|---|---|
| Publication | source records, `publication` | `unknown`, `unpublished`, `preprint`, `peer-reviewed`, `revised`, `withdrawn` |
| Mathematical claim | claim records, `status.mathematical` | `conjecture`, `proof-claimed`, `partial-result`, `conditional-result`, `established-theorem`, `disputed`, `refuted` |
| Formalization | formalization records, `status.formalization` | `unknown`, `not-formalized`, `statement-formalized`, `partially-formalized`, `conditional-proof`, `kernel-checked`, `independently-reproduced` |
| Semantic audit | audit records, `semantic.level` | `not-audited`, `statement-compared`, `assumptions-checked`, `axiom-dependencies-checked`, `independently-reviewed` |

Every assertion records `value`, `as_of`, `method` and `checked_by`, and where relevant
`target_version`, `evidence`, `limits` and `until`. `unknown` means nobody has looked;
`not-formalized` means someone searched and says where.

A claim record does not store a formalization or audit status of its own. Those are read from
the formalization and audit records that point to it, so that the two cannot drift apart.

## 4. Lean audits, minimum

- Pin `lean-toolchain`, Mathlib and other dependencies (lockfile) and the commit of the audited
  repository. An audit runs at the commit the formalization record pins.
- Keep the actual output of the build and of `#print axioms` for the audited declarations.
- Accepted axioms: `propext`, `Classical.choice`, `Quot.sound`. Anything else, and `sorryAx`
  in particular, is reported, and limits the status the formalization can have.
- Compare the type, quantifiers, definitions, hypotheses and scope of the formal statement with
  the source. A successful build with no semantic comparison is reported as such.
- A timeout is a timeout (`result: timeout`), not a failed proof. Restoring build outputs from
  a cache is not a kernel re-check; say so in `environment.cache`.
- Results reported by an external project are not copied as independent verification.
- In Lean code written for this project: no `sorry`, no `admit`, no new axioms, and no
  weakening of a definition to make a proof go through.

## 5. Rules the validator enforces

`scripts/validate.py` rejects a record when:

1. it is not at `data/<type>/<slug>.yaml`, or its `id` is not `<type>/<slug>`;
2. its YAML has duplicate keys or non-string keys (YAML 1.2 booleans only; dates stay strings);
3. it does not conform to `schemas/<type>.schema.json`;
4. it names a record that does not exist, or names itself;
5. a status other than `conjecture` (mathematical), `unknown` (publication) or
   `unknown`/`statement-formalized`/`partially-formalized` (formalization) has no evidence;
6. two current mathematical statuses contradict each other (`established-theorem` with
   `refuted`, `disputed` or `conjecture`; `refuted` with `conjecture`);
7. an assertion's `until` is earlier than its `as_of`;
8. a formalization is `conditional-proof`, `kernel-checked` or `independently-reproduced`
   without an audit record that targets it, ran at its pinned commit, is of kind `axioms` or
   `full`, and passed; or that audit reports `sorryAx`; or, for the last two values, reports an
   axiom outside the three accepted ones; or, for `independently-reproduced`, none of the audits
   is independent;
9. a logical edge (`implies`, `conditionally-implies`, `equivalent`, `uses`) has no evidence or
   does not connect two claims; an edge without logical evidence is recorded as `related` or
   `analogue`;
10. an edge with `basis: kernel-checked` cites no passing audit;
11. a source marked as checked has no `checked_on` and `checked_by`; a failed or abandoned
    attempt has no `failure_reason`;
12. a relative link in a Markdown file is broken or leaves the repository.

The validator cannot judge meaning. Reviewers check that the evidence says what the record
claims it says.

## 6. Prior art first

Before adding a record or starting a task, search the existing records and the prior-art
registry of `hirorylabo/iut-proof-explorer` (`prior-art/registry.tsv`, `PRIOR_ART.md`).
Reuse a pinned declaration or an existing record rather than restating it, and credit it.
