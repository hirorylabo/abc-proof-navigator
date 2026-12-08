# Project context

## 1. Vision

> **One conjecture. Many paths.**
> We are committed to the conjecture, not to any single approach.

ABC Proof Navigator is meant to become an open research map of the approaches to the abc
conjecture, for humans and AI agents: routes, claims, sources, formal developments, audits,
open tasks and failed attempts, each with its evidence, so that people can choose where to work
and check what has been done. It is independent of any one theory: it does not assume that IUT,
or any other route, is correct or incorrect.

Even without a settled answer to abc, the accumulated records of what is established, what is
claimed, what is formalized and what failed are the product. Full text:
[master plan, section 1](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md).

## 2. Where the project stands

- Phase 1 merged in PR #1 of the earlier private repository. The [IUT track](data/track/iut.yaml) now indexes statements,
  declarations, open problems and rejected approaches at a specific research commit.
- The other seven tracks remain stubs. The [inventory](INVENTORY.md#7-phase-2-inheritance)
  records the sources inspected in Phase 2 and how to reproduce the registry import.

## 3. Rules that take precedence over the master plan

The project's rules, set by its owner, win where the [master plan](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md)
says otherwise. Phase 1 adopted these adjustments.

| Master plan | Adopted |
|---|---|
| Section 2.1: a LANA research fork with upstream pull requests | No push, pull request or issue to `lana-agents` or any other third-party repository. No fork is created, because a fork of a public repository is public ([INVENTORY.md](INVENTORY.md), section 4); on 2026-12-07 the owner decided that no formal fork is made. IUT research is in `hirorylabo/iut-proof-explorer` (private until its publication, planned for 2026-12-11), cross-referenced from here. Any change is the owner's decision. |
| Section 0.4: repository creation, pushes, visibility changes, deployment and posting within the permissions available | On 2026-12-07 the owner decided to publish this repository and `iut-proof-explorer` as open source; this repository was published on 2026-12-08. Any other visibility change, deployment, external posting or paid service is the owner's decision. |
| Section 5.2: suggested layout `routes/<route>/`, `sources/`, `audits/`, `research-tasks/` | One record per file at `data/<type>/<slug>.yaml`. Tracks are tags, so a record that concerns several routes has a single home, and phases that run in parallel do not edit the same file. Directories are created when they get content. |
| `.github/workflows/` | No workflow. `scripts/check.sh` runs the checks in a cloud session, as the owner decided for the research repository on 2026-12-02. |
| Research priorities | Unchanged. The order of the IUT research in `iut-proof-explorer` (its `OPEN_PROBLEMS.md`; the owner deferred work on Problem 8(c) step 3 during OSS preparation) is not set by this repository. |
| Wording | No "proved", "correct", "first" or "only" for IUT, Corollary 3.12 or abc ([RESEARCH_POLICY.md](RESEARCH_POLICY.md), section 2). |

## 4. Landscape

Eight areas, from master plan section 3. A to G are mathematical routes or related frameworks;
H is a cross-cutting means of formalization and verification. They are not presented as
independent complete routes to a proof.

| Code | Track | Record |
|---|---|---|
| A | IUT / LANA | [data/track/iut.yaml](data/track/iut.yaml) |
| B | Kirti Joshi / Arithmetic Teichmüller Spaces | [data/track/joshi-ats.yaml](data/track/joshi-ats.yaml) |
| C | Héctor Pasten / Shimura curves | [data/track/pasten.yaml](data/track/pasten.yaml) |
| D | Transcendence theory (Baker, Stewart–Yu, Zhang) | [data/track/transcendence.yaml](data/track/transcendence.yaml) |
| E | Analytic number theory | [data/track/analytic.yaml](data/track/analytic.yaml) |
| F | Vojta / Diophantine geometry | [data/track/vojta.yaml](data/track/vojta.yaml) |
| G | Function field analogues | [data/track/function-field.yaml](data/track/function-field.yaml) |
| H | AI-assisted formal mathematics | [data/track/ai-formalization.yaml](data/track/ai-formalization.yaml) |

The common target is [the abc conjecture](data/claim/abc-conjecture.yaml), with explicit
hypotheses and quantifiers. Other formulations (for example formal-conjectures' finiteness
form) are listed beside it and are not assumed equivalent until compared.

## 5. Hybrid repository architecture

| Layer | Repository | Visibility | Role |
|---|---|---|---|
| Navigator | `hirorylabo/abc-proof-navigator` (this repository) | public since 2026-12-08 | Cross-route records, schemas, validation; later the web portal |
| IUT research | `hirorylabo/iut-proof-explorer`, branch `cursor/iut-unexplored-paths-1a7c` | private; publication planned for 2026-12-11 as a new independent repository | Lean research on top of `lana-agents/iut`; the source of the IUT track's formalization records |
| Upstream | `lana-agents/iut` | public, third party | Referenced at pinned commits only |
| LANA fork (master plan section 2.1) | not created | would be public | Not made (the owner's decision, 2026-12-07) |

How the layers refer to each other:

- A Navigator record points into `iut-proof-explorer` by repository, commit and path or
  declaration. The Navigator does not copy Lean code.
- `iut-proof-explorer` does not depend on the Navigator. A link from its README to the Navigator
  would be a change to that repository and needs the owner's approval.
- External repositories are recorded as source records with their license and the revision
  that was checked.

```mermaid
flowchart LR
    U["lana-agents/iut (public, third party)"] -->|pinned commit| R["iut-proof-explorer (new independent repository, not a fork)"]
    R -->|"repo + commit + declaration"| N["abc-proof-navigator (public)"]
    X["other routes: papers and repositories"] -->|source records| N
```

The diagram shows references between repositories, not logical implications.

## 6. Record types

| Type | Directory | Holds |
|---|---|---|
| Research Track | `data/track/` | Name, scope, people, key claims and open tasks of an area |
| Claim | `data/claim/` | A statement with hypotheses and quantifiers, where it is stated, its mathematical status |
| Source | `data/source/` | A paper, repository or site: locator, version, license, who checked it and when |
| Dependency | `data/dependency/` | A typed edge: implication, conditional implication, use, critique, revision, relation |
| Formalization | `data/formalization/` | Code for a claim at a pinned commit, and how faithful it is |
| Audit | `data/audit/` | What was run, where, with which result, axioms and limits |
| Research Task | `data/task/` | A bounded task with target, prerequisites, barriers and a checkable completion condition |
| Research Attempt | `data/attempt/` | One try and its outcome, failures included, with steps to reproduce |

The contracts are in [schemas/](schemas/) and the rules in
[RESEARCH_POLICY.md](RESEARCH_POLICY.md).
