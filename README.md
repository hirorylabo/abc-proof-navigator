# ABC Proof Navigator

> **One conjecture. Many paths.**

A research map of the approaches to the abc conjecture, for humans and AI agents: claims,
sources, formal developments, audits, open tasks and failed attempts, each with its evidence.

**Early public beta (v0.1.0-beta), published on 2026-12-08.** Only the
[IUT track](data/track/iut.yaml) has content: it links the comparator, local indeterminacy
results and eight open problems to a pinned research revision. That revision belongs to the IUT
research repository, which is not public yet (its publication is planned for 2026-12-11), so
outside readers cannot open those references until then. The other seven tracks are stubs.
There is no web portal yet; the data are YAML records and a validator. This beta is not the
v0.1.0 release of Phase 9 of the [roadmap](ROADMAP.md), whose completion criteria are not met.
[Release notes](RELEASE_NOTES.md) · [Inheritance and verification](INVENTORY.md#7-phase-2-inheritance) ·
[Roadmap](ROADMAP.md) · [Handoff](HANDOFF.md) · [日本語](README.ja.md)

## What it is

- A machine-readable index of the abc landscape: YAML records in [data/](data/), one per file,
  with JSON Schemas in [schemas/](schemas/) and a validator that also enforces the evidence
  rules of the [research policy](RESEARCH_POLICY.md). Documents, a web portal and task lists
  for agents are to be generated from these records (Phases 5 and 6).
- Neutral between routes. It does not assume that IUT, or any other route, is correct or
  incorrect, and it records claims, disputes, failures and corrections alike.
- Independent. It is inspired by the open formalization work of the LANA project, and is not
  affiliated with or endorsed by LANA or by any author whose work it records.

It is not a proof, an assessment of researchers, or a copy of other projects' code: external
works are linked at pinned revisions.

A source record stays `unverified` until someone opens the source and records who checked it,
when and how (`retrieval`). Most source records are still `unverified`, including nearly all of
those imported from the IUT prior-art registry, which keep that registry's own review notes.
Check the source itself before relying on a record.

## Layout

| Path | Contents |
|---|---|
| `data/<type>/<slug>.yaml` | Records: `track`, `claim`, `source`, `dependency`, `formalization`, `audit`, `task`, `attempt` |
| `schemas/` | JSON Schema (draft 2020-12) for each record type, with shared definitions |
| `scripts/validate.py` | Layout, YAML, schema, references, policy rules and Markdown links |
| `scripts/check.sh` | The validator and its tests |
| `tests/` | Tests of each rule, on an invented fixture |

## Quick start

```sh
python3 -m pip install -r requirements.txt
./scripts/check.sh
```

This repository uses SHA-256 object ids, a public preview on GitHub, so cloning it needs Git
2.30 or later ([GitHub's note](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories)).

## Documents

- [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md): purpose, landscape, repository architecture, and
  the project rules that override the master plan
- [RESEARCH_POLICY.md](RESEARCH_POLICY.md): evidence, wording and status rules
- [AGENTS.md](AGENTS.md): how agents, and humans, work here
- [ROADMAP.md](ROADMAP.md) and [HANDOFF.md](HANDOFF.md): phase status and the next step
- [INVENTORY.md](INVENTORY.md): existing assets, licenses and what may be published
- [ABC_PROOF_NAVIGATOR_MASTER_PLAN.md](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md): the master plan, as
  written by the project owner

## Related repositories

- [`hirorylabo/iut-proof-explorer`](https://github.com/hirorylabo/iut-proof-explorer): Lean
  research on IUT, on top of `lana-agents/iut`. Not public yet: it is to be published as a new
  independent repository, not a GitHub fork, on 2026-12-11 (planned). The research pin recorded
  here is then replaced by the corresponding revision of that repository
  ([HANDOFF.md](HANDOFF.md)).
- [`lana-agents/iut`](https://github.com/lana-agents/iut) (public, Apache-2.0 at the pinned
  base commit): referenced at pinned commits only.

## License

| Part | License |
|---|---|
| Code: `scripts/`, `schemas/`, `tests/`, `requirements.txt` and similar | [Apache-2.0](LICENSE) |
| Data: `data/`, and documents: `*.md` | [CC BY 4.0](LICENSE-DATA) |

Third-party works (papers, repositories, Lean code) are linked at pinned revisions and are not
copied; they stay under their own licenses. To cite this project, see
[CITATION.cff](CITATION.cff).
