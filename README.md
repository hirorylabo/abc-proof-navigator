# ABC Proof Navigator

> **One conjecture. Many paths.**

A research map of the approaches to the abc conjecture, for humans and AI agents: claims,
sources, formal developments, audits, open tasks and failed attempts, each with its evidence.

**Private, pre-alpha.** The [IUT track](data/track/iut.yaml) links the comparator, local
indeterminacy results and eight open problems to a pinned research revision. The other seven
tracks are stubs. Phase 2 is partial while the public LANA fork is on hold.
[Inheritance and verification](INVENTORY.md#7-phase-2-inheritance) · [Roadmap](ROADMAP.md) ·
[Handoff](HANDOFF.md) · [日本語](README.ja.md)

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

- `hirorylabo/iut-proof-explorer` (private): Lean research on IUT, on top of `lana-agents/iut`.
- [`lana-agents/iut`](https://github.com/lana-agents/iut) (public, Apache-2.0 at the pinned
  base commit): referenced at pinned commits only.

## License

Not chosen yet. The repository is private, and a license will be decided before any release
([INVENTORY.md](INVENTORY.md), section 6). Third-party works are linked, not copied.
