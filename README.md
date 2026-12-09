# ABC Proof Navigator

> **One conjecture. Many paths.**

A research map of the approaches to the abc conjecture, for humans and AI agents: claims,
sources, formal developments, audits, open tasks and failed attempts, each with its evidence.
The repository is built so that you can contribute with your own AI agent, on spare quota and
with whichever model is strongest for you at the time: pick one task, reserve it, run the
checks, open a pull request ([how](#contribute-with-your-own-ai-agent)). Any agent that can run
shell commands will do: acceptance rests on the checks and the evidence, not on which model
wrote it. The map is not a proof of the abc conjecture.

**Early public beta (v0.1.0-beta), published on 2026-12-08.** The
[IUT track](data/track/iut.yaml) links the comparator, local indeterminacy results and eight open
problems to a pinned revision of the IUT research repository
[`hirorylabo/iut-proof-explorer`](https://github.com/hirorylabo/iut-proof-explorer), public since
the same day. Six more tracks (Pasten / Shimura curves, transcendence theory, analytic number
theory, Vojta, function field analogues, AI-assisted formal mathematics) have sourced seed records
added on 2026-12-08; the Joshi track is still a stub. There is no web portal yet; the data are YAML records and a validator. This beta is not the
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

## Contribute with your own AI agent

Each open task in [data/task/](data/task/) is sized for one session: it names its targets,
when it is done (`done_when`) and how to verify it (`verify`). The checks are plain Python and
run in seconds, so any agent, harness or model can take part; nothing here assumes a
particular model or a paid service.

1. Pick a task whose `state` is `open`, and read its attempts in [data/attempt/](data/attempt/)
   so that a known dead end is not repeated.
2. Reserve it: open a draft pull request or an issue that names the task id. A reservation
   lapses after 72 hours without progress.
3. Give your agent the starter prompt below, or follow [AGENTS.md](AGENTS.md) yourself.
4. Run `./scripts/check.sh` and open a pull request to `main` that says what you verified and
   what you did not. A failed attempt with its reason is a contribution too.

What is accepted, and what is not, is in [CONTRIBUTING.md](CONTRIBUTING.md). Lean work on IUT
itself goes to the IUT research repository (see [Related repositories](#related-repositories)),
which has its own claim process.

<details>
<summary>Optional starter prompt for a coding agent</summary>

```text
You are contributing to ABC Proof Navigator, a research map of the approaches to the abc
conjecture, kept as YAML records with a validator. Your goal for this session is ONE task
from data/task/, or ONE new or corrected record with its evidence.

1. Read AGENTS.md and RESEARCH_POLICY.md first and follow them. Pick one task whose state is
   open. Read the records it targets and its attempts in data/attempt/, so that you do not
   repeat a known dead end.
2. Check the open pull requests and issues for the task id. If none holds it, open (or ask
   your operator to open) a draft pull request or an issue that names it. A reservation
   lapses after 72 hours without progress.
3. Record only what you checked. A source you have not opened keeps
   retrieval.status: unverified. Every status says when, how, by whom and on what evidence.
   For Lean, the evidence is the declaration's type and #print axioms, not a docstring or a
   report. Never write that IUT, Corollary 3.12 or the abc conjecture is proved or correct,
   or that a result is the first or the only one.
4. Edit or add records as data/<type>/<slug>.yaml following schemas/. Run
   python3 -m pip install -r requirements.txt once, then ./scripts/check.sh until it
   prints OK.
5. If the task turns out to be blocked or mistaken, add data/attempt/<slug>.yaml with the
   reason and the steps to reproduce. That counts as a result.
6. Open a pull request to main. If the task's done_when is met, set its state to done in
   the same pull request. Say what you changed, what you verified and how, and what you did
   not verify. Do not edit HANDOFF.md or ROADMAP.md for a single task.
```

</details>

## Documents

- [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md): purpose, landscape, repository architecture, and
  the project rules that override the master plan
- [RESEARCH_POLICY.md](RESEARCH_POLICY.md): evidence, wording and status rules
- [AGENTS.md](AGENTS.md): how agents, and humans, work here
- [CONTRIBUTING.md](CONTRIBUTING.md): how to contribute one task, and what is accepted
- [ROADMAP.md](ROADMAP.md) and [HANDOFF.md](HANDOFF.md): phase status and the next step
- [INVENTORY.md](INVENTORY.md): existing assets, licenses and what may be published
- [ABC_PROOF_NAVIGATOR_MASTER_PLAN.md](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md): the master plan, as
  written by the project owner

## Related repositories

- [`hirorylabo/iut-proof-explorer`](https://github.com/hirorylabo/iut-proof-explorer): Lean
  research on IUT, on top of `lana-agents/iut`, public since 2026-12-08 as a new independent
  repository, not a GitHub fork. Its records here pin `0677c951eeef9676a2c024e008b3bb264bf5451b`.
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
