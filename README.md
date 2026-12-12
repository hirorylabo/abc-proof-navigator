# ABC Proof Navigator

[日本語はこちら](#日本語) · [Research records](data/) · [Open tasks](data/task/) · [Contribute with an AI agent](#contribute-with-your-own-ai-agent) · [Release notes](RELEASE_NOTES.md)

**One conjecture. Many paths.** Follow a claim about the abc conjecture to its source, the hypotheses it uses, the Lean statement if one exists, and the work still open. Each record links to the evidence behind its status.

Start with the [constant-bound formulation](data/claim/abc-conjecture.yaml) and the [finite-exceptional-set formulation](data/claim/abc-finiteness.yaml). The index keeps them separate. In the IUT track, [the conditional implication](data/dependency/iut-variant-implies-abc-finiteness.yaml) assumes a variant of Corollary 3.12 and leads to the finiteness formulation. The premise remains open. This project makes no claim to have settled abc or verified IUT.

## At a glance

The YAML files under [data/](data/) are the authority for every count and arrow below. A figure repeats those records. It does not add a mathematical conclusion. Read [RESEARCH_POLICY.md](RESEARCH_POLICY.md) before treating a status as anything else.

### Records and how they link

```mermaid
flowchart TB
  subgraph records ["Records under data"]
    Track["track · 8"]
    Claim["claim · 32"]
    Source["source · 94"]
    Dep["dependency · 6"]
    Form["formalization · 19 · all statement-formalized"]
    Audit["audit · 0"]
    Task["task · 13 · state open"]
    Attempt["attempt · 5 · outcome failed"]
  end
  Track -->|"field key_claims"| Claim
  Track -->|"field open_tasks"| Task
  Claim -->|"field tracks"| Track
  Claim -->|"field stated_in"| Source
  Dep -->|"fields from and to · both claims"| Claim
  Form -->|"field claim"| Claim
  Form -->|"fields repo and commit"| Source
  Task -->|"field targets"| Claim
  Attempt -->|"field task"| Task
  Audit -.->|"schema target is a formalization · no record is stored"| Form
```

A track is a way in, not a claim that the area is a complete route to abc. Claims name a statement and a mathematical status. Sources name a paper, repository, or page, with a retrieval status of their own. A dependency is a typed edge. A formalization points at a claim and at a pinned commit. An audit would record a run against a formalization. This repository has no audit file. Tasks are bounded pieces of work. Attempts record what was tried, including failures. The contracts are [schemas/](schemas/).

### How this repository sits next to IUT Proof Explorer

The pinned snapshot is commit `e6f465051011b4cd93c0094abeaf7fa24314cc9c` of [hirorylabo/iut-proof-explorer](https://github.com/hirorylabo/iut-proof-explorer/tree/e6f465051011b4cd93c0094abeaf7fa24314cc9c). The source record is [source/hirorylabo-iut-proof-explorer](data/source/hirorylabo-iut-proof-explorer.yaml). Its retrieval status is `verified` as of 2026-12-12. That check inspected the snapshot. It is not a mathematical audit.

```mermaid
flowchart LR
  Lana["lana-agents/iut · public third party · b4a9966"]
  Explorer["hirorylabo/iut-proof-explorer · e6f4650"]
  Nav["abc-proof-navigator · this repository"]
  Src["source/hirorylabo-iut-proof-explorer · retrieval verified"]
  Reg["prior-art/registry.tsv · 68 rows at that commit"]
  Imp["scripts/import_iut_registry.py · offline git show"]
  Forms["17 formalization records · statement-formalized"]
  Snap["scripts/check_iut_snapshot.py · optional · not part of check.sh"]
  Lana -->|"pinned baseline · this repository records no fork"| Explorer
  Explorer -->|"locator commit"| Src
  Src --> Nav
  Explorer --> Reg
  Reg -->|"no network"| Imp
  Imp -->|"adds registry · existing retrieval stays · new rows start unverified"| Nav
  Explorer -->|"file and declaration at the pinned commit"| Forms
  Forms --> Nav
  Nav --> Snap
  Snap -->|"registry, revision, toolchain, library pins, declaration spellings"| Explorer
  Explorer -.->|"PROJECT_CONTEXT · December 12 README links back · no dependency on Navigator"| Nav
```

[lana-agents/iut at `b4a9966ffe09b5019b57e05b2497972b22799e4a`](https://github.com/lana-agents/iut/tree/b4a9966ffe09b5019b57e05b2497972b22799e4a) is the public baseline named in the [IUT guide](IUT.md). Navigator does not copy Lean sources. Seventeen formalization records use that explorer repository and that commit. Sixteen have `correspondence: model-choice`. [formalization/iut-theorem110](data/formalization/iut-theorem110.yaml) has `correspondence: unknown`. The other two formalizations are [Mathlib's Polynomial.abc](data/formalization/mathlib-polynomial-abc.yaml) and [the Zhang Lean statement](data/formalization/zhang-subexp-lean.yaml), both `correspondence: faithful` and both `statement-formalized`. None of the 19 is recorded as kernel-checked.

Sixty-eight source records carry a `registry` block taken from `prior-art/registry.tsv` at the same commit. The importer reads that committed TSV with `git show`. On a source that already exists, it adds the `registry` field and leaves `retrieval.status` unchanged. A source created from a new row starts at `retrieval.status: unverified`. A registry block keeps another project's review history. Navigator retrieval is a separate field. A row that disappears from a later snapshot keeps its previous pin here until a reviewer decides what to do with it.

The optional comparison is not part of `./scripts/check.sh`. From a Navigator checkout, after the [Python setup](#check-the-data), with a sibling checkout that contains the pinned commit:

```sh
python3 scripts/check_iut_snapshot.py ../iut-proof-explorer
```

The script checks the registry, revision, toolchain, library pins, declaration spellings, and attempt references. It does not establish types or logical dependencies. Details and the Lean inspection commands are in [IUT.md](IUT.md#compare-two-checkouts).

### Tracks, status counts, and the six dependency records

Claims and tasks may list more than one track, so the numbers in a node are membership counts, not a partition of the 32 claims or the 13 tasks. Five claims list two tracks: [abc-finiteness](data/claim/abc-finiteness.yaml) lists A and H, [mason-stothers](data/claim/mason-stothers.yaml) lists G and H, [pasten-invent-subexp-abc](data/claim/pasten-invent-subexp-abc.yaml) and [pasten-2612-02284-loglog](data/claim/pasten-2612-02284-loglog.yaml) list C and D, and [zhang-subexp-log-c](data/claim/zhang-subexp-log-c.yaml) lists D and H. [claim/abc-conjecture](data/claim/abc-conjecture.yaml) lists no track. Track A’s `key_claims` list has 19 entries. Three further claims also list `track/iut`: [iut-all-complex-hull-defect](data/claim/iut-all-complex-hull-defect.yaml), [iut-galois-packet-index](data/claim/iut-galois-packet-index.yaml), and [iut-packet-shell-additivity](data/claim/iut-packet-shell-additivity.yaml). Track H is cross-cutting. Every claim and task that lists H also lists another track. Track B has `data_status: stub` and no claim record.

```mermaid
flowchart TB
  subgraph trackA ["A · seeded"]
    Anode["IUT / LANA · 22 claims · 8 open tasks"]
  end
  subgraph trackB ["B · stub"]
    Bnode["Joshi / Arithmetic Teichmüller Spaces · 0 claims"]
  end
  subgraph trackC ["C · seeded"]
    Cnode["Pasten / Shimura curves · 3 claims · 1 open task"]
  end
  subgraph trackD ["D · seeded"]
    Dnode["Transcendence theory · 5 claims · 1 open task"]
  end
  subgraph trackE ["E · seeded"]
    Enode["Analytic number theory · 1 claim · 1 open task"]
  end
  subgraph trackF ["F · seeded"]
    Fnode["Vojta / Diophantine geometry · 1 claim · 1 open task"]
  end
  subgraph trackG ["G · seeded"]
    Gnode["Function field analogues · 1 claim · 1 open task"]
  end
  subgraph trackH ["H · cross-cutting · seeded"]
    Hnode["AI-assisted formal mathematics · 3 claims · 3 open tasks"]
  end
```

Each claim stores a list of dated mathematical assertions. The table uses the assertion that has no `until` date. [claim/iut-ism-factor-transport](data/claim/iut-ism-factor-transport.yaml) also has an older `conjecture` assertion with `until: 2026-12-11`, which is not counted again. These 32 current values are not a measure of progress.

| Current mathematical status | Claims |
|---|---|
| `conjecture` | 9 |
| `partial-result` | 13 |
| `conditional-result` | 7 |
| `proof-claimed` | 2 |
| `established-theorem` | 1 |

The two `proof-claimed` records are [Pasten's arXiv:2612.02284 statement, as claimed by the author](data/claim/pasten-2612-02284-loglog.yaml) and [Zhang's statement, as claimed by the author](data/claim/zhang-subexp-log-c.yaml). Each record says that it reports the author's statement and does not assert it. The `established-theorem` value is [Mason–Stothers for polynomials](data/claim/mason-stothers.yaml). Seven claims are `conditional-result`. The figure shows dependency edges only. It does not draw the other claims.

Arrow direction follows each dependency record, from `from` to `to`. A solid arrow is one of the six dependency records. The dotted arrow is the `abc_formulation` field on the finiteness claim. That field is not a dependency, and the two formulations are not recorded as equivalent. [The comparison note](data/claim/abc-conjecture.yaml) says they have not been compared here. Twenty-three claims appear in no dependency record. Among them are [Stewart–Tijdeman 1986](data/claim/stewart-tijdeman-1986.yaml), [Stewart–Yu 2001](data/claim/stewart-yu-2001.yaml), and [the BCLT counting bounds](data/claim/bclt-exceptional-set.yaml).

```mermaid
flowchart TB
  COR["claim/iut-cor312-variant · conjecture"]
  FIN["claim/abc-finiteness · conjecture"]
  ABC["claim/abc-conjecture · conjecture"]
  VOJ["claim/vojta-truncated-conjecture · conjecture"]
  MS["claim/mason-stothers · established-theorem"]
  SHIM["claim/pasten-shimura-valuation-product · partial-result"]
  INV["claim/pasten-invent-subexp-abc · partial-result"]
  LOG["claim/pasten-2612-02284-loglog · proof-claimed"]
  ZH["claim/zhang-subexp-log-c · proof-claimed"]
  COR -->|"conditionally-implies · basis claimed"| FIN
  FIN -.->|"field abc_formulation · not recorded as equivalent"| ABC
  VOJ -->|"implies · basis established"| ABC
  MS -->|"analogue · not a logical derivation"| ABC
  INV -->|"uses · basis claimed"| SHIM
  LOG -->|"uses · basis claimed"| SHIM
  LOG -->|"related · not a logical edge"| ZH
```

- [dependency/iut-variant-implies-abc-finiteness](data/dependency/iut-variant-implies-abc-finiteness.yaml). Kind `conditionally-implies`, basis `claimed`. The condition is that the concrete variant inequality holds for every `Iut.InitialThetaData.{0}`. The premise remains open. The same implication is also stored as [claim/iut-variant-to-abc](data/claim/iut-variant-to-abc.yaml), status `conditional-result`, with [formalization/iut-variant-to-abc](data/formalization/iut-variant-to-abc.yaml) at `statement-formalized`. That pair is not a second dependency edge. A kernel audit has not been entered.
- [dependency/vojta-truncated-implies-abc](data/dependency/vojta-truncated-implies-abc.yaml). Kind `implies`, basis `established`, for the projective line with divisor [0] + [1] + [infinity]. The record's notes say the step from Pasten's formulation (1.3) to `claim/abc-conjecture` was not re-derived here. [task/vojta-p1](data/task/vojta-p1.yaml) is open.
- [dependency/mason-stothers-analogue-abc](data/dependency/mason-stothers-analogue-abc.yaml). Kind `analogue`. The notes call it an analogy. Neither statement is derived from the other.
- [dependency/pasten-invent-uses-shimura-valuation-product](data/dependency/pasten-invent-uses-shimura-valuation-product.yaml). Kind `uses`, basis `claimed`. Which steps of the argument use the cited theorem was not traced here. [task/pasten-p1](data/task/pasten-p1.yaml) is open.
- [dependency/pasten-2612-02284-uses-shimura-valuation-product](data/dependency/pasten-2612-02284-uses-shimura-valuation-product.yaml). Kind `uses`, basis `claimed`. The use is stated by the author. The argument was not checked here.
- [dependency/pasten-2612-02284-related-zhang-subexp](data/dependency/pasten-2612-02284-related-zhang-subexp.yaml). Kind `related`. The notes say the preprint does not say that Zhang's argument has been checked. No logical edge is recorded between those two claims.

### Checks and the contribution path

```mermaid
flowchart TD
  Pick["Pick one task whose state is open"]
  ReadA["Read attempts for that task in data/attempt"]
  Hold["Reserve the task id · draft pull request or issue · lapses after 72 hours without progress"]
  Edit["Edit data records · or add a failed attempt"]
  Sh["./scripts/check.sh"]
  Val["scripts/validate.py · schema, ids, evidence rules, local Markdown links"]
  Tests["python3 -m unittest discover -s tests"]
  Pull["Pull request to main · state what was verified and what was not"]
  Snap["Optional sibling-checkout compare · check_iut_snapshot.py"]
  Pick --> ReadA --> Hold --> Edit --> Sh
  Sh --> Val --> Pull
  Sh --> Tests --> Pull
  Edit -.->|"not part of check.sh"| Snap
```

`./scripts/check.sh` runs `scripts/validate.py` and the unit tests. It does not run Lean, and it does not run the IUT snapshot compare. There is no workflow file under `.github/workflows/`. The [starter prompt](#contribute-with-your-own-ai-agent) and [AGENTS.md](AGENTS.md) are the entry points for an AI agent. [CONTRIBUTING.md](CONTRIBUTING.md) says what is accepted. The owner decides the merge.

## Explore the eight tracks

**December 12 beta snapshot.** Seven tracks contain research records. Track B has a scope description pending review. H covers tools and verification across the mathematical tracks.

| Track | Read a record | Investigate |
|---|---|---|
| [A · IUT / LANA](data/track/iut.yaml) | [Two log-volume gaps](IUT.md) | [Transport the local action to each factor](data/task/iut-p8.yaml) |
| [B · Joshi / Arithmetic Teichmüller Spaces](data/track/joshi-ats.yaml) | Scope only | [Review in progress](https://github.com/hirorylabo/abc-proof-navigator/pull/2) |
| [C · Pasten / Shimura curves](data/track/pasten.yaml) | [Bounds under extra conditions](data/claim/pasten-invent-subexp-abc.yaml) | [Check effectivity in the preprint](data/task/pasten-p1.yaml) |
| [D · Transcendence theory](data/track/transcendence.yaml) | [Stewart–Yu bound](data/claim/stewart-yu-2001.yaml) | [Inspect Zhang's Lean formalization](data/task/zhang-subexp-audit.yaml) |
| [E · Analytic number theory](data/track/analytic.yaml) | [Counting exceptional triples](data/claim/bclt-exceptional-set.yaml) | [Locate the version checked in Lean](data/task/bclt-lean-check.yaml) |
| [F · Diophantine geometry](data/track/vojta.yaml) | [Vojta's conjecture](data/claim/vojta-truncated-conjecture.yaml) | [Trace the deduction on the projective line](data/task/vojta-p1.yaml) |
| [G · Function field analogues](data/track/function-field.yaml) | [Mason–Stothers for polynomials](data/claim/mason-stothers.yaml) | [Inspect Mathlib's Polynomial.abc](data/task/mathlib-polynomial-abc-audit.yaml) |
| [H · AI-assisted formal mathematics](data/track/ai-formalization.yaml) | [Formal statements](data/formalization/) | [Review a past attempt before starting](data/attempt/) |

There are **32 claims, 94 sources, 6 dependencies, 19 formalization records, 13 open tasks and 5 recorded attempts**. Of the sources, 77 await direct verification. The other 17 have `retrieval.status: verified`. A registry entry preserves another project's review history. Navigator records its own retrieval separately.

All formalizations are indexed at `statement-formalized`. That label covers both theorem statements and open propositions. Navigator has **zero independent audit records**. Read the [evidence policy](RESEARCH_POLICY.md) before interpreting a status. This independent project has no affiliation with LANA or the authors it indexes.

## Check the data

The [YAML records](data/) and [schemas](schemas/) work locally. No Lean installation or hosted portal is required. From the source directory, run the following with Python 3.13 and a POSIX shell.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
./scripts/check.sh
```

This checks the records, evidence rules, local links and tests. External sources require separate review. For the optional offline comparison with the pinned [IUT Proof Explorer snapshot](https://github.com/hirorylabo/iut-proof-explorer/tree/e6f465051011b4cd93c0094abeaf7fa24314cc9c), see [the IUT guide](IUT.md#compare-two-checkouts). Navigator uses SHA-256 Git objects. Use Git 2.30 or later to clone it, or unpack the source archive.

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

[The IUT guide](IUT.md) links to the companion Lean repository and its [LANA baseline](https://github.com/lana-agents/iut/tree/b4a9966ffe09b5019b57e05b2497972b22799e4a). The [Navigator inventory](INVENTORY.md) records provenance.

## License

| Part | License |
|---|---|
| Code: `scripts/`, `schemas/`, `tests/`, `requirements.txt` and similar | [Apache-2.0](LICENSE) |
| Data: `data/`, and documents: `*.md` | [CC BY 4.0](LICENSE-DATA) |

Third-party works retain their own licenses. See [attribution](NOTICE). To cite this project, see
[CITATION.cff](CITATION.cff).

<a id="日本語"></a>

## 日本語

[English](#abc-proof-navigator) · [研究データ](data/) · [未解決の課題](data/task/) · [AI と参加する](#contribute) · [更新履歴](RELEASE_NOTES.md)

**ABC 予想に関する主張には、どんな仮定が必要でしょうか。** この研究地図では、命題から出典、Lean での記述、残された課題、過去の試行までたどれます。

まず、ABC 予想を[定数を使って述べる形](data/claim/abc-conjecture.yaml)と[例外が有限個だと述べる形](data/claim/abc-finiteness.yaml)を読み比べてください。IUT 分野で収録した[条件付きの含意](data/dependency/iut-variant-implies-abc-finiteness.yaml)は、系 3.12 の変種を仮定して、後者を導くものです。仮定は未解決です。IUT 全体の検証や ABC 予想の解決を報告するものではありません。

### 記録のつながり

図の根拠は [data/](data/) の YAML です。図は記録にある件数と関係だけを描きます。記録にない結論は足しません。状態の読み方は [研究方針](RESEARCH_POLICY.md) にあります。

```mermaid
flowchart TB
  subgraph records ["data 配下の記録"]
    Track["track · 8 件"]
    Claim["claim · 32 件"]
    Source["source · 94 件"]
    Dep["dependency · 6 件"]
    Form["formalization · 19 件 · すべて statement-formalized"]
    Audit["audit · 0 件"]
    Task["task · 13 件 · state open"]
    Attempt["attempt · 5 件 · outcome failed"]
  end
  Track -->|"項目 key_claims"| Claim
  Track -->|"項目 open_tasks"| Task
  Claim -->|"項目 tracks"| Track
  Claim -->|"項目 stated_in"| Source
  Dep -->|"項目 from と to · 両端は claim"| Claim
  Form -->|"項目 claim"| Claim
  Form -->|"項目 repo と commit"| Source
  Task -->|"項目 targets"| Claim
  Attempt -->|"項目 task"| Task
  Audit -.->|"スキーマ上の対象は formalization · 記録は無い"| Form
```

track は入り口であり、その分野だけで ABC 予想に至る、という主張ではありません。claim は命題と数学的状態です。source は論文、リポジトリ、またはページで、取得の状態は別に持ちます。dependency は型の付いた辺です。formalization は命題と、固定したコミットを指します。audit は形式化に対する実行の記録になる想定です。このリポジトリに audit のファイルはありません。task は区切られた作業、attempt は試行の記録で、失敗も含みます。形は [schemas/](schemas/) にあります。

### IUT Proof Explorer との関係

固定しているスナップショットは [hirorylabo/iut-proof-explorer](https://github.com/hirorylabo/iut-proof-explorer/tree/e6f465051011b4cd93c0094abeaf7fa24314cc9c) のコミット `e6f465051011b4cd93c0094abeaf7fa24314cc9c` です。出典記録は [source/hirorylabo-iut-proof-explorer](data/source/hirorylabo-iut-proof-explorer.yaml) で、retrieval は 2026-12-12 時点の `verified` です。これはスナップショットを見た記録であり、数学的な監査ではありません。

```mermaid
flowchart LR
  Lana["lana-agents/iut · 公開の第三者 · b4a9966"]
  Explorer["hirorylabo/iut-proof-explorer · e6f4650"]
  Nav["abc-proof-navigator · このリポジトリ"]
  Src["source/hirorylabo-iut-proof-explorer · retrieval verified"]
  Reg["prior-art/registry.tsv · そのコミットの 68 行"]
  Imp["scripts/import_iut_registry.py · オフラインの git show"]
  Forms["formalization 17 件 · statement-formalized"]
  Snap["scripts/check_iut_snapshot.py · 任意 · check.sh の外"]
  Lana -->|"固定した基線 · このリポジトリはフォークを記録していない"| Explorer
  Explorer -->|"locator の commit"| Src
  Src --> Nav
  Explorer --> Reg
  Reg -->|"ネットワークを使わない"| Imp
  Imp -->|"registry を足す · 既存の retrieval は維持 · 新しい行は unverified"| Nav
  Explorer -->|"固定コミットのファイルと宣言"| Forms
  Forms --> Nav
  Nav --> Snap
  Snap -->|"registry、revision、toolchain、library pins、宣言の綴り"| Explorer
  Explorer -.->|"PROJECT_CONTEXT の記録 · 12月12日の README から戻るリンク · Navigator には依存しない"| Nav
```

[lana-agents/iut の `b4a9966ffe09b5019b57e05b2497972b22799e4a`](https://github.com/lana-agents/iut/tree/b4a9966ffe09b5019b57e05b2497972b22799e4a) は、[IUT の読み方](IUT.md) が指す公開の基線です。Navigator は Lean のソースをコピーしません。formalization 17 件がそのリポジトリとそのコミットを指します。16 件は `correspondence: model-choice` です。[formalization/iut-theorem110](data/formalization/iut-theorem110.yaml) は `correspondence: unknown` です。残る 2 件は [Mathlib の Polynomial.abc](data/formalization/mathlib-polynomial-abc.yaml) と [Zhang の Lean の記述](data/formalization/zhang-subexp-lean.yaml) で、どちらも `correspondence: faithful` かつ `statement-formalized` です。19 件とも kernel-checked とは記録されていません。

source 68 件は、同じコミットの `prior-art/registry.tsv` から取った `registry` 項目を持ちます。取り込みは `git show` で、コミット済みの TSV を読みます。すでにある source には `registry` を足し、`retrieval.status` は変えません。新しい行から作る source は `retrieval.status: unverified` から始まります。registry は取り込み元の調査履歴です。Navigator での取得確認は別の項目です。新しいスナップショットで行が消えても、ここでは以前のピンを、確認する人が扱うまで残します。

この照合は `./scripts/check.sh` には入りません。[Python の準備](#ja-check) のあと、固定コミットを含む隣のチェックアウトに対して、Navigator のルートから次を実行します。

```sh
python3 scripts/check_iut_snapshot.py ../iut-proof-explorer
```

registry、revision、toolchain、library pins、宣言の綴り、attempt の参照を見ます。型や論理的な依存は決められません。Lean での確認手順は [IUT.md](IUT.md#compare-two-checkouts) にあります。[IUT Proof Explorer の日本語ガイド](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/docs/ja.md) は、相手の配布側の説明です。

### 分野、状態の件数、6 件の dependency

主張と課題は複数の track を持ち得るので、ノードの数は所属の件数です。32 件や 13 件を、重複なく分けた数ではありません。2 つの track を持つ claim は 5 件です。[abc-finiteness](data/claim/abc-finiteness.yaml) は A と H、[mason-stothers](data/claim/mason-stothers.yaml) は G と H、[pasten-invent-subexp-abc](data/claim/pasten-invent-subexp-abc.yaml) と [pasten-2612-02284-loglog](data/claim/pasten-2612-02284-loglog.yaml) は C と D、[zhang-subexp-log-c](data/claim/zhang-subexp-log-c.yaml) は D と H です。[claim/abc-conjecture](data/claim/abc-conjecture.yaml) は track を持ちません。track A の `key_claims` は 19 件です。ほかに [iut-all-complex-hull-defect](data/claim/iut-all-complex-hull-defect.yaml)、[iut-galois-packet-index](data/claim/iut-galois-packet-index.yaml)、[iut-packet-shell-additivity](data/claim/iut-packet-shell-additivity.yaml) が `track/iut` を持ちます。H は横断的な手段です。H を持つ claim と task は、必ず別の track も持ちます。B は `data_status: stub` で、claim はありません。

```mermaid
flowchart TB
  subgraph trackA ["A · seeded"]
    Anode["IUT / LANA · claim 22 件 · task 8 件"]
  end
  subgraph trackB ["B · stub"]
    Bnode["Joshi / 数論的タイヒミュラー空間 · claim 0 件"]
  end
  subgraph trackC ["C · seeded"]
    Cnode["Pasten / 志村曲線 · claim 3 件 · task 1 件"]
  end
  subgraph trackD ["D · seeded"]
    Dnode["超越数論 · claim 5 件 · task 1 件"]
  end
  subgraph trackE ["E · seeded"]
    Enode["解析的整数論 · claim 1 件 · task 1 件"]
  end
  subgraph trackF ["F · seeded"]
    Fnode["Vojta / ディオファントス幾何 · claim 1 件 · task 1 件"]
  end
  subgraph trackG ["G · seeded"]
    Gnode["関数体の類似 · claim 1 件 · task 1 件"]
  end
  subgraph trackH ["H · cross-cutting · seeded"]
    Hnode["AI 支援の形式数学 · claim 3 件 · task 3 件"]
  end
```

各 claim の数学的状態は、日付付きの列です。表は `until` の無い表明を数えています。[claim/iut-ism-factor-transport](data/claim/iut-ism-factor-transport.yaml) には `until: 2026-12-11` の古い `conjecture` があり、それとは重ねて数えていません。この 32 件は進捗の割合ではありません。

| 現在の数学的状態 | 件数 |
|---|---|
| `conjecture` | 9 |
| `partial-result` | 13 |
| `conditional-result` | 7 |
| `proof-claimed` | 2 |
| `established-theorem` | 1 |

`proof-claimed` の 2 件は、[著者が述べている arXiv:2612.02284 の命題](data/claim/pasten-2612-02284-loglog.yaml) と、[著者が述べている Zhang の命題](data/claim/zhang-subexp-log-c.yaml) です。どちらも著者の記述を載せる記録で、記録の側ではその命題を断言していません。`established-theorem` は [多項式の Mason–Stothers](data/claim/mason-stothers.yaml) です。`conditional-result` は 7 件です。次の図は dependency の辺だけを描きます。それ以外の claim は描いていません。

矢印の向きは dependency の `from` から `to` です。実線は 6 件の dependency です。点線は finiteness 側の項目 `abc_formulation` で、dependency ではなく、2 つの定式化が同値だとは記録されていません。[比較のメモ](data/claim/abc-conjecture.yaml) は、ここでは比較していない、と書いています。dependency に現れない claim は 23 件です。その中に [Stewart–Tijdeman 1986](data/claim/stewart-tijdeman-1986.yaml)、[Stewart–Yu 2001](data/claim/stewart-yu-2001.yaml)、[BCLT の個数の評価](data/claim/bclt-exceptional-set.yaml) があります。

```mermaid
flowchart TB
  COR["claim/iut-cor312-variant · conjecture"]
  FIN["claim/abc-finiteness · conjecture"]
  ABC["claim/abc-conjecture · conjecture"]
  VOJ["claim/vojta-truncated-conjecture · conjecture"]
  MS["claim/mason-stothers · established-theorem"]
  SHIM["claim/pasten-shimura-valuation-product · partial-result"]
  INV["claim/pasten-invent-subexp-abc · partial-result"]
  LOG["claim/pasten-2612-02284-loglog · proof-claimed"]
  ZH["claim/zhang-subexp-log-c · proof-claimed"]
  COR -->|"conditionally-implies · basis claimed"| FIN
  FIN -.->|"項目 abc_formulation · 同値とは記録されていない"| ABC
  VOJ -->|"implies · basis established"| ABC
  MS -->|"analogue · 論理的な導出ではない"| ABC
  INV -->|"uses · basis claimed"| SHIM
  LOG -->|"uses · basis claimed"| SHIM
  LOG -->|"related · 論理的な辺ではない"| ZH
```

- [dependency/iut-variant-implies-abc-finiteness](data/dependency/iut-variant-implies-abc-finiteness.yaml)。種類は `conditionally-implies`、basis は `claimed` です。条件は、具体的な変種の不等式が、すべての `Iut.InitialThetaData.{0}` で成り立つことです。前提は未解決です。同じ含意は [claim/iut-variant-to-abc](data/claim/iut-variant-to-abc.yaml) にもあり、数学的状態は `conditional-result`、[formalization/iut-variant-to-abc](data/formalization/iut-variant-to-abc.yaml) は `statement-formalized` です。これは 2 本目の dependency ではありません。kernel の audit は入っていません。
- [dependency/vojta-truncated-implies-abc](data/dependency/vojta-truncated-implies-abc.yaml)。種類は `implies`、basis は `established` です。射影直線で、因子は [0] + [1] + [infinity] です。注記は、Pasten の式 (1.3) から `claim/abc-conjecture` への段を、ここでは導き直していない、と書いています。[task/vojta-p1](data/task/vojta-p1.yaml) は `open` です。
- [dependency/mason-stothers-analogue-abc](data/dependency/mason-stothers-analogue-abc.yaml)。種類は `analogue` です。注記は類似だとしています。どちらの命題も、もう一方から導いたものではありません。
- [dependency/pasten-invent-uses-shimura-valuation-product](data/dependency/pasten-invent-uses-shimura-valuation-product.yaml)。種類は `uses`、basis は `claimed` です。引用された定理を、論証のどの段が使うかは、ここではたどっていません。[task/pasten-p1](data/task/pasten-p1.yaml) は `open` です。
- [dependency/pasten-2612-02284-uses-shimura-valuation-product](data/dependency/pasten-2612-02284-uses-shimura-valuation-product.yaml)。種類は `uses`、basis は `claimed` です。使っている、と書いているのは著者です。その論証はここでは確認していません。
- [dependency/pasten-2612-02284-related-zhang-subexp](data/dependency/pasten-2612-02284-related-zhang-subexp.yaml)。種類は `related` です。注記は、プレプリントが Zhang の論証を確認したとは書いていない、としています。この 2 つの claim の間に論理的な辺はありません。

### 検査と参加の流れ

```mermaid
flowchart TD
  Pick["state が open の課題を 1 件選ぶ"]
  ReadA["その課題の attempt を data/attempt で読む"]
  Hold["課題 id を draft PR か Issue で予約する · 進捗が無いと 72 時間で失効"]
  Edit["data の記録を編集する · または失敗した試行を足す"]
  Sh["./scripts/check.sh"]
  Val["scripts/validate.py · schema、id、根拠の規則、リポジトリ内の Markdown リンク"]
  Tests["python3 -m unittest discover -s tests"]
  Pull["main への pull request · 確かめたことと確かめていないことを書く"]
  Snap["任意の隣のチェックアウト照合 · check_iut_snapshot.py"]
  Pick --> ReadA --> Hold --> Edit --> Sh
  Sh --> Val --> Pull
  Sh --> Tests --> Pull
  Edit -.->|"check.sh には入っていない"| Snap
```

`./scripts/check.sh` は `scripts/validate.py` と単体テストを実行します。Lean は実行せず、IUT スナップショットの照合もしません。`.github/workflows/` に workflow はありません。AI エージェントの入り口は、英語節の[定型プロンプト](#contribute-with-your-own-ai-agent)と [AGENTS.md](AGENTS.md) です。受け付ける貢献は [CONTRIBUTING.md](CONTRIBUTING.md) にあります。マージを決めるのはオーナーです。

## 8分野をたどる

**2026年12月12日のベータ版更新分**では 7 分野に研究記録があり、B は概要のみです。H は複数の分野にまたがる形式化と検証の手段を扱います。

| 分野 | 読む | 調べる |
|---|---|---|
| [A · IUT / LANA](data/track/iut.yaml) | [対数体積の評価の差を比較する](IUT.md) | [各因子に作用を移せるか](data/task/iut-p8.yaml) |
| [B · Joshi / 数論的タイヒミュラー空間](data/track/joshi-ats.yaml) | 概要のみ | [レビュー待ちの提案](https://github.com/hirorylabo/abc-proof-navigator/pull/2) |
| [C · Pasten / 志村曲線](data/track/pasten.yaml) | [追加条件のもとでの評価](data/claim/pasten-invent-subexp-abc.yaml) | [プレプリントの定数は計算できるか](data/task/pasten-p1.yaml) |
| [D · 超越数論](data/track/transcendence.yaml) | [Stewart–Yu の評価](data/claim/stewart-yu-2001.yaml) | [Zhang の Lean コードを点検する](data/task/zhang-subexp-audit.yaml) |
| [E · 解析的整数論](data/track/analytic.yaml) | [例外となる三つ組の個数](data/claim/bclt-exceptional-set.yaml) | [Lean で検査した版を特定する](data/task/bclt-lean-check.yaml) |
| [F · ディオファントス幾何](data/track/vojta.yaml) | [Vojta 予想](data/claim/vojta-truncated-conjecture.yaml) | [射影直線上での導出をたどる](data/task/vojta-p1.yaml) |
| [G · 関数体での類似命題](data/track/function-field.yaml) | [多項式の Mason–Stothers 定理](data/claim/mason-stothers.yaml) | [Mathlib の Polynomial.abc を調べる](data/task/mathlib-polynomial-abc-audit.yaml) |
| [H · AI 支援の形式数学](data/track/ai-formalization.yaml) | [形式化の記録](data/formalization/) | [先に過去の試行を読む](data/attempt/) |

命題 32 件、出典 94 件、依存関係 6 件、形式化 19 件、未解決の課題 13 件、過去の試行 5 件を収録しました。出典のうち 77 件は Navigator での原典確認が済んでいません。残り 17 件の retrieval は `verified` です。取り込み元が行った調査と、Navigator での確認を区別しています。

形式化の状態はすべて `statement-formalized` です。定理と、目標を定義した段階の命題の両方を含みます。Navigator 独自の監査記録は 0 件です。[研究方針](RESEARCH_POLICY.md)で、状態ごとに必要な根拠を説明しています。LANA や収録対象の研究者から独立したプロジェクトです。

<a id="ja-check"></a>

## 手元で検査する

[YAML データ](data/)と[スキーマ](schemas/)は、Lean をインストールせずに検査できます。ソースのディレクトリに移動し、Python 3.13 とシェルで次のコマンドを実行します。

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
./scripts/check.sh
```

データ、根拠の記載ルール、内部リンク、テストを検査します。外部の出典の内容は別に確認する必要があります。IUT の配布版との照合方法は[連携ガイド](IUT.md#compare-two-checkouts)にあります。Navigator は Git の SHA-256 形式を使っています。Git 2.30 以降で取得するか、配布アーカイブを展開してください。

[プロジェクトの文脈](PROJECT_CONTEXT.md) · [研究方針](RESEARCH_POLICY.md) · [参加方法](CONTRIBUTING.md) · [エージェント向け手順](AGENTS.md) · [ロードマップ](ROADMAP.md) · [引き継ぎ](HANDOFF.md) · [目録](INVENTORY.md) · [全体計画](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md)

<a id="contribute"></a>

## 手元の AI エージェントで参加する

[data/task/](data/task/) の未着手の課題は、1 回のセッションで扱える大きさにしてあります。各課題には、対象、完了の条件（`done_when`）、確かめ方（`verify`）が書いてあります。検査は Python だけで数秒で終わるので、どのエージェント、ハーネス、モデルでも参加できます。特定のモデルや有料サービスは前提にしていません。

1. `state` が `open` の課題を選び、[data/attempt/](data/attempt/) にある過去の試行を読んで、同じ行き止まりを繰り返さないようにします。
2. 課題 id を書いた draft PR か Issue で予約します。進捗がないまま 72 時間たつと予約は失効します。
3. エージェントには [英語の定型プロンプト](#contribute-with-your-own-ai-agent) を渡すか、自分で [AGENTS.md](AGENTS.md) に従います。
4. `./scripts/check.sh` を通し、確かめたことと確かめていないことを書いて `main` へ PR を出します。理由つきの失敗した試行も貢献です。

受け付ける貢献と受け付けないものは [CONTRIBUTING.md](CONTRIBUTING.md) にあります。IUT そのものの Lean の作業は、[関連リポジトリ](#関連リポジトリ) の研究リポジトリで受け付けていて、そちらにも予約の手順があります。

## 関連リポジトリ

[IUT Proof Explorer 日本語ガイド](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/docs/ja.md)では、2 つの評価の仮定と、Lean で確認する手順を紹介しています。[IUT 分野の読み方](IUT.md)から元の宣言に移動できます。

## ライセンス

| 部分 | ライセンス |
|---|---|
| コード（`scripts/`、`schemas/`、`tests/`、`requirements.txt` など） | [Apache-2.0](LICENSE) |
| データ（`data/`）と文書（`*.md`） | [CC BY 4.0](LICENSE-DATA) |

原論文と外部の Lean コードは各出典のライセンスに従います。[出典と帰属](NOTICE)を確認してください。引用は [CITATION.cff](CITATION.cff) を参照してください。
