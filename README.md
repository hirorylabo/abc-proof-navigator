# ABC Proof Navigator

[日本語はこちら](#日本語) · [Research records](data/) · [Open tasks](data/task/) · [Contribute with an AI agent](#contribute-with-your-own-ai-agent) · [Release notes](RELEASE_NOTES.md)

**One conjecture. Many paths.** Follow a claim about the abc conjecture to its source, the hypotheses it uses, the Lean statement if one exists, and the work still open. Each record links to the evidence behind its status.

Start with the [constant-bound formulation](data/claim/abc-conjecture.yaml) and the [finite-exceptional-set formulation](data/claim/abc-finiteness.yaml). The index keeps them separate. In the IUT track, [the conditional implication](data/dependency/iut-variant-implies-abc-finiteness.yaml) assumes a variant of Corollary 3.12 and leads to the finiteness formulation. The premise remains open. This project makes no claim to have settled abc or verified IUT.

**[Compare the integer abc statements](ABC.md#integer-abc)** · Follow OpenAI's finite-exception declaration to the external checks, inspect the explicit constant published by Alpöge after his joint work using Claude, and locate the open IUT premise.

## At a glance

The YAML files under [data/](data/) are the authority for every count and arrow below. A figure repeats those records. It does not add a mathematical conclusion. Read [RESEARCH_POLICY.md](RESEARCH_POLICY.md) before treating a status as anything else.

### Records and how they link

```mermaid
flowchart TB
  subgraph records ["Records under data"]
    Track["track · 8"]
    Claim["claim · 35"]
    Source["source · 99"]
    Dep["dependency · 6"]
    Form["formalization · 23 · statement-formalized"]
    Audit["audit · 0"]
    Task["task · 16 · open"]
    Attempt["attempt · 5 · failed"]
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
  Audit -.->|"schema target is a formalization"| Form
```

A track is a way in, not a claim that the area is a complete route to abc. Claims name a statement and a mathematical status. Sources name a paper, repository, or page, with a retrieval status of their own. A dependency is a typed edge. A formalization points at a claim and at a pinned commit. An audit would record a run against a formalization. This repository has no audit file. Tasks are bounded pieces of work. Attempts record what was tried, including failures. The contracts are [schemas/](schemas/).

### How this repository sits next to IUT Proof Explorer

The pinned snapshot is commit `e6f465051011b4cd93c0094abeaf7fa24314cc9c` of [hirorylabo/iut-proof-explorer](https://github.com/hirorylabo/iut-proof-explorer/tree/e6f465051011b4cd93c0094abeaf7fa24314cc9c). The source record is [source/hirorylabo-iut-proof-explorer](data/source/hirorylabo-iut-proof-explorer.yaml). The record preserves the 12 December snapshot inspection and the 13 December public source comparison. Retrieval is separate from mathematical review.

```mermaid
flowchart TB
  Lana["lana-agents/iut · public third party · b4a9966"]
  Explorer["hirorylabo/iut-proof-explorer · e6f4650"]
  Nav["abc-proof-navigator · this repository"]
  Src["source/hirorylabo-iut-proof-explorer · retrieval verified"]
  Reg["prior-art/registry.tsv · 68 rows at the pin"]
  Imp["scripts/import_iut_registry.py · offline git show"]
  Forms["formalization · 18 · statement-formalized"]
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

[lana-agents/iut at `b4a9966ffe09b5019b57e05b2497972b22799e4a`](https://github.com/lana-agents/iut/tree/b4a9966ffe09b5019b57e05b2497972b22799e4a) is the public baseline named in the [IUT guide](IUT.md). Navigator does not copy Lean sources. The diagram counts formalizations at the Explorer pin, including the [comparison of two local formulations](data/formalization/iut-classical-abc-iff-finiteness.yaml). Read each record's `correspondence` with its stated scope. The other records cover [OpenAI](data/claim/openai-abc.yaml), [Mathlib's Polynomial.abc](data/formalization/mathlib-polynomial-abc.yaml) and [Zhang](data/formalization/zhang-subexp-lean.yaml).

The importer reads `prior-art/registry.tsv` from that commit with `git show`. On a source that already exists, it adds the `registry` field and leaves `retrieval.status` unchanged. A source created from a new row starts at `retrieval.status: unverified`. A registry block keeps another project's review history. Navigator retrieval is a separate field. A row that disappears from a later snapshot keeps its previous pin here until a reviewer decides what to do with it.

The optional comparison is not part of `./scripts/check.sh`. From a Navigator checkout, after the [Python setup](#check-the-data), with a sibling checkout that contains the pinned commit:

```sh
python3 scripts/check_iut_snapshot.py ../iut-proof-explorer
```

The script checks the registry, revision, toolchain, library pins, declaration spellings, and attempt references. It does not establish types or logical dependencies. Details and the Lean inspection commands are in [IUT.md](IUT.md#compare-two-checkouts).

### Tracks, statuses and dependencies

The table counts membership via `tracks`. A claim or task can belong to several tracks. The [common bound](data/claim/abc-conjecture.yaml) has no track tag. H includes both shared records and comparisons specific to H. The [H index](data/track/ai-formalization.yaml) also points to related claims from elsewhere.

| Track | `data_status` | Claims that list the track | Open tasks that list the track |
|---|---|---:|---:|
| A · IUT / LANA | `seeded` | 22 | 8 |
| B · Kirti Joshi / Arithmetic Teichmüller Spaces | `stub` | 0 | 0 |
| C · Héctor Pasten / Shimura curves | `seeded` | 3 | 1 |
| D · Transcendence theory (Baker, Stewart–Yu, Zhang) | `seeded` | 5 | 1 |
| E · Analytic number theory | `seeded` | 1 | 1 |
| F · Vojta / Diophantine geometry | `seeded` | 1 | 1 |
| G · Function field analogues | `seeded` | 1 | 1 |
| H · AI-assisted formal mathematics (cross-cutting) | `seeded` | 6 | 6 |

Count each record once per current value, ignoring assertions with `until`. Different current statuses may coexist. [One case with history](data/claim/iut-ism-factor-transport.yaml) illustrates why rows of assertions cannot simply be counted. Publication and retrieval describe sources. Mathematical status describes claims.

| Axis | Current status | Records |
|---|---|---:|
| `mathematical` | `conditional-result` | 7 |
| `mathematical` | `conjecture` | 9 |
| `mathematical` | `established-theorem` | 1 |
| `mathematical` | `partial-result` | 14 |
| `mathematical` | `proof-claimed` | 4 |
| `publication` | `peer-reviewed` | 8 |
| `publication` | `preprint` | 10 |
| `publication` | `unknown` | 77 |
| `publication` | `unpublished` | 8 |
| `retrieval` | `unreachable` | 1 |
| `retrieval` | `unverified` | 76 |
| `retrieval` | `verified` | 22 |
| `formalization` | `statement-formalized` | 23 |

`proof-claimed` attributes a result to the authors. See [OpenAI](data/claim/openai-abc.yaml), [Alpöge and collaborator](data/claim/alpoge-abc-rationals.yaml), [Pasten](data/claim/pasten-2612-02284-loglog.yaml) and [Zhang](data/claim/zhang-subexp-log-c.yaml). The [Mason–Stothers theorem](data/claim/mason-stothers.yaml) concerns polynomials.

Solid arrows follow `dependency` records from `from` to `to`. Read the kind on each edge. Dotted `abc_formulation` arrows are references. The [comparison](ABC.md#integer-abc) adds no logical edges. In particular, `Iut.Cor312VariantHolds → _root_.ABC` has an open premise.

<!-- data:dependencies -->

```mermaid
flowchart TB
  C0["claim/abc-conjecture · conjecture"]
  C1["claim/abc-finiteness · conjecture"]
  C2["claim/alpoge-abc-rationals · proof-claimed"]
  C3["claim/iut-classical-abc-iff-finiteness · partial-result"]
  C4["claim/iut-cor312-variant · conjecture"]
  C5["claim/iut-variant-to-abc · conditional-result"]
  C6["claim/mason-stothers · established-theorem"]
  C7["claim/openai-abc · proof-claimed"]
  C8["claim/pasten-2612-02284-loglog · proof-claimed"]
  C9["claim/pasten-invent-subexp-abc · partial-result"]
  C10["claim/pasten-shimura-valuation-product · partial-result"]
  C11["claim/vojta-truncated-conjecture · conjecture"]
  C12["claim/zhang-subexp-log-c · proof-claimed"]
  C4 -->|"conditionally-implies · basis claimed"| C1
  C6 -->|"analogue"| C0
  C8 -->|"related"| C12
  C8 -->|"uses · basis claimed"| C10
  C9 -->|"uses · basis claimed"| C10
  C11 -->|"implies · basis established"| C0
  C1 -.->|"abc_formulation · reference"| C0
  C2 -.->|"abc_formulation · reference"| C0
  C3 -.->|"abc_formulation · reference"| C1
  C5 -.->|"abc_formulation · reference"| C1
  C7 -.->|"abc_formulation · reference"| C1
```

<!-- /data:dependencies -->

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

**13 December 2026 JST.** Tracks A and C–H contain research records. Track B has a scope description pending review. H covers tools and verification across the mathematical tracks.

| Track | Read a record | Investigate |
|---|---|---|
| [A · IUT / LANA](data/track/iut.yaml) | [Two log-volume gaps](IUT.md) | [Transport the local action to each factor](data/task/iut-p8.yaml) |
| [B · Joshi / Arithmetic Teichmüller Spaces](data/track/joshi-ats.yaml) | Scope only | [Review in progress](https://github.com/hirorylabo/abc-proof-navigator/pull/2) |
| [C · Pasten / Shimura curves](data/track/pasten.yaml) | [Bounds under extra conditions](data/claim/pasten-invent-subexp-abc.yaml) | [Check effectivity in the preprint](data/task/pasten-p1.yaml) |
| [D · Transcendence theory](data/track/transcendence.yaml) | [Stewart–Yu bound](data/claim/stewart-yu-2001.yaml) | [Inspect Zhang's Lean formalization](data/task/zhang-subexp-audit.yaml) |
| [E · Analytic number theory](data/track/analytic.yaml) | [Counting exceptional triples](data/claim/bclt-exceptional-set.yaml) | [Locate the version checked in Lean](data/task/bclt-lean-check.yaml) |
| [F · Diophantine geometry](data/track/vojta.yaml) | [Vojta's conjecture](data/claim/vojta-truncated-conjecture.yaml) | [Trace the deduction on the projective line](data/task/vojta-p1.yaml) |
| [G · Function field analogues](data/track/function-field.yaml) | [Mason–Stothers for polynomials](data/claim/mason-stothers.yaml) | [Inspect Mathlib's Polynomial.abc](data/task/mathlib-polynomial-abc-audit.yaml) |
| [H · AI-assisted formal mathematics](data/track/ai-formalization.yaml) | [Integer abc comparison](ABC.md#integer-abc) | [Check the conversions](data/task/abc-integer-correspondence.yaml) |

<!-- data:summary -->

35 claims, 99 sources, 6 dependencies, 23 formalization records, 16 open tasks and 5 attempts. Navigator has **0 audit records**.

<!-- /data:summary -->

The [external report](data/source/sutherland-abc-verification.yaml) covers specific challenge files. The status `statement-formalized` includes theorem signatures and open propositions. [How to read the evidence](RESEARCH_POLICY.md). This independent project has no affiliation with LANA or the authors it indexes.

## Check the data

The [YAML records](data/) and [schemas](schemas/) work locally. No Lean installation or hosted portal is required. From the source directory, run the following with Python 3.13 and a POSIX shell.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
./scripts/check.sh
```

When the data change, run `python3 scripts/update_readme.py` to refresh the tables, diagrams and GitHub copy before running the checks.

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

**[整数 abc の比較表を開く](ABC.md#整数-abc)** · OpenAI の有限例外形から外部の検査ログへ進み、Alpöge 氏らが Claude を利用して発表した命題の定数と、IUT 側に残る前提を確かめられます。

### 記録のつながり

図の根拠は [data/](data/) の YAML です。図は記録にある件数と関係だけを描きます。記録にない結論は足しません。状態の読み方は [研究方針](RESEARCH_POLICY.md) にあります。

```mermaid
flowchart TB
  subgraph records ["data 配下の記録"]
    Track["track · 8 件"]
    Claim["claim · 35 件"]
    Source["source · 99 件"]
    Dep["dependency · 6 件"]
    Form["formalization · 23 件 · statement-formalized"]
    Audit["audit · 0 件"]
    Task["task · 16 件 · open"]
    Attempt["attempt · 5 件 · failed"]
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
  Audit -.->|"スキーマ上の対象は formalization"| Form
```

track は入り口であり、その分野だけで ABC 予想に至る、という主張ではありません。claim は命題と数学的状態です。source は論文、リポジトリ、またはページで、取得の状態は別に持ちます。dependency は型の付いた辺です。formalization は命題と、固定したコミットを指します。audit は形式化に対する実行の記録になる想定です。このリポジトリに audit のファイルはありません。task は区切られた作業、attempt は試行の記録で、失敗も含みます。形は [schemas/](schemas/) にあります。

### IUT Proof Explorer との関係

固定しているスナップショットは [hirorylabo/iut-proof-explorer](https://github.com/hirorylabo/iut-proof-explorer/tree/e6f465051011b4cd93c0094abeaf7fa24314cc9c) のコミット `e6f465051011b4cd93c0094abeaf7fa24314cc9c` です。出典記録は [source/hirorylabo-iut-proof-explorer](data/source/hirorylabo-iut-proof-explorer.yaml) に12月12日の配布版の確認と13日の公開原典の照合を残しています。取得と数学的な監査は別に扱います。

```mermaid
flowchart TB
  Lana["lana-agents/iut · 公開の第三者 · b4a9966"]
  Explorer["hirorylabo/iut-proof-explorer · e6f4650"]
  Nav["abc-proof-navigator · このリポジトリ"]
  Src["source/hirorylabo-iut-proof-explorer · retrieval verified"]
  Reg["prior-art/registry.tsv · 固定版の 68 行"]
  Imp["scripts/import_iut_registry.py · オフラインの git show"]
  Forms["formalization · 18 件 · statement-formalized"]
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

[lana-agents/iut の `b4a9966ffe09b5019b57e05b2497972b22799e4a`](https://github.com/lana-agents/iut/tree/b4a9966ffe09b5019b57e05b2497972b22799e4a) は、[IUT の読み方](IUT.md) が指す公開の基線です。Navigator は Lean のソースをコピーしません。図の形式化件数は、[二つの定義の対応](data/formalization/iut-classical-abc-iff-finiteness.yaml)を含め、Explorer の固定版を参照する記録の数です。`correspondence` の対象は各記録に明記しています。ほかに [OpenAI](data/claim/openai-abc.yaml)、[Mathlib の Polynomial.abc](data/formalization/mathlib-polynomial-abc.yaml)、[Zhang](data/formalization/zhang-subexp-lean.yaml) の記録があります。

取り込みは `git show` で、コミット済みの TSV を読みます。すでにある source には `registry` を足し、`retrieval.status` は変えません。新しい行から作る source は `retrieval.status: unverified` から始まります。registry は取り込み元の調査履歴です。Navigator での取得確認は別の項目です。新しいスナップショットで行が消えても、ここでは以前のピンを、確認する人が扱うまで残します。

この照合は `./scripts/check.sh` には入りません。[Python の準備](#ja-check) のあと、固定コミットを含む隣のチェックアウトに対して、Navigator のルートから次を実行します。

```sh
python3 scripts/check_iut_snapshot.py ../iut-proof-explorer
```

registry、revision、toolchain、library pins、宣言の綴り、attempt の参照を見ます。型や論理的な依存は決められません。Lean での確認手順は [IUT.md](IUT.md#compare-two-checkouts) にあります。[IUT Proof Explorer の日本語ガイド](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/docs/ja.md) は、相手の配布側の説明です。

### 分野、状態、依存関係

表は `tracks` の所属ごとに数えています。複数の分野に属する命題や課題があり、[共通の定数上界形](data/claim/abc-conjecture.yaml)には分野の指定がありません。H には共有の記録と H 独自の比較があります。[H の索引](data/track/ai-formalization.yaml)からは他分野の関連命題にも進めます。

| 分野 | `data_status` | その分野を挙げる claim | その分野を挙げる未解決の task |
|---|---|---:|---:|
| A · IUT / LANA | `seeded` | 22 | 8 |
| B · Kirti Joshi / 数論的タイヒミュラー空間 | `stub` | 0 | 0 |
| C · Héctor Pasten / 志村曲線 | `seeded` | 3 | 1 |
| D · 超越数論（Baker、Stewart–Yu、Zhang） | `seeded` | 5 | 1 |
| E · 解析的整数論 | `seeded` | 1 | 1 |
| F · Vojta / ディオファントス幾何学 | `seeded` | 1 | 1 |
| G · 関数体の類似 | `seeded` | 1 | 1 |
| H · AI 支援の形式数学（横断） | `seeded` | 6 | 6 |

`until` を持つ過去の表明を除き、現在の値ごとに同じ記録を1回だけ数えます。異なる状態は並存できます。[履歴の例](data/claim/iut-ism-factor-transport.yaml)のように、表明の行数とは異なります。出版と取得は出典について、数学的状態は命題についての記録です。

| 評価軸 | 現在の状態 | 記録数 |
|---|---|---:|
| `mathematical` | `conditional-result` | 7 |
| `mathematical` | `conjecture` | 9 |
| `mathematical` | `established-theorem` | 1 |
| `mathematical` | `partial-result` | 14 |
| `mathematical` | `proof-claimed` | 4 |
| `publication` | `peer-reviewed` | 8 |
| `publication` | `preprint` | 10 |
| `publication` | `unknown` | 77 |
| `publication` | `unpublished` | 8 |
| `retrieval` | `unreachable` | 1 |
| `retrieval` | `unverified` | 76 |
| `retrieval` | `verified` | 22 |
| `formalization` | `statement-formalized` | 23 |

`proof-claimed` は著者らの主張として収録したものです。[OpenAI](data/claim/openai-abc.yaml)、[Alpöge 氏ら](data/claim/alpoge-abc-rationals.yaml)、[Pasten](data/claim/pasten-2612-02284-loglog.yaml)、[Zhang](data/claim/zhang-subexp-log-c.yaml) の各記録を参照してください。[Mason–Stothers の定理](data/claim/mason-stothers.yaml)の対象は多項式です。

実線の向きは `dependency` の `from` から `to` です。各辺の種類を確認してください。点線の `abc_formulation` は参照です。[比較表](ABC.md#整数-abc)に伴う論理的な辺の追加はありません。特に `Iut.Cor312VariantHolds → _root_.ABC` の前提は未解決です。

<!-- data:dependencies -->

```mermaid
flowchart TB
  C0["claim/abc-conjecture · conjecture"]
  C1["claim/abc-finiteness · conjecture"]
  C2["claim/alpoge-abc-rationals · proof-claimed"]
  C3["claim/iut-classical-abc-iff-finiteness · partial-result"]
  C4["claim/iut-cor312-variant · conjecture"]
  C5["claim/iut-variant-to-abc · conditional-result"]
  C6["claim/mason-stothers · established-theorem"]
  C7["claim/openai-abc · proof-claimed"]
  C8["claim/pasten-2612-02284-loglog · proof-claimed"]
  C9["claim/pasten-invent-subexp-abc · partial-result"]
  C10["claim/pasten-shimura-valuation-product · partial-result"]
  C11["claim/vojta-truncated-conjecture · conjecture"]
  C12["claim/zhang-subexp-log-c · proof-claimed"]
  C4 -->|"conditionally-implies · basis claimed"| C1
  C6 -->|"analogue"| C0
  C8 -->|"related"| C12
  C8 -->|"uses · basis claimed"| C10
  C9 -->|"uses · basis claimed"| C10
  C11 -->|"implies · basis established"| C0
  C1 -.->|"abc_formulation · 参照"| C0
  C2 -.->|"abc_formulation · 参照"| C0
  C3 -.->|"abc_formulation · 参照"| C1
  C5 -.->|"abc_formulation · 参照"| C1
  C7 -.->|"abc_formulation · 参照"| C1
```

<!-- /data:dependencies -->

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

### 8分野をたどる

**2026年12月13日（日本時間）** 時点で A と C〜H に研究記録があり、B は概要のみです。H は複数の分野にまたがる形式化と検証の手段を扱います。

| 分野 | 読む | 調べる |
|---|---|---|
| [A · IUT / LANA](data/track/iut.yaml) | [対数体積の評価の差を比較する](IUT.md) | [各因子に作用を移せるか](data/task/iut-p8.yaml) |
| [B · Joshi / 数論的タイヒミュラー空間](data/track/joshi-ats.yaml) | 概要のみ | [レビュー待ちの提案](https://github.com/hirorylabo/abc-proof-navigator/pull/2) |
| [C · Pasten / 志村曲線](data/track/pasten.yaml) | [追加条件のもとでの評価](data/claim/pasten-invent-subexp-abc.yaml) | [プレプリントの定数は計算できるか](data/task/pasten-p1.yaml) |
| [D · 超越数論](data/track/transcendence.yaml) | [Stewart–Yu の評価](data/claim/stewart-yu-2001.yaml) | [Zhang の Lean コードを点検する](data/task/zhang-subexp-audit.yaml) |
| [E · 解析的整数論](data/track/analytic.yaml) | [例外となる三つ組の個数](data/claim/bclt-exceptional-set.yaml) | [Lean で検査した版を特定する](data/task/bclt-lean-check.yaml) |
| [F · ディオファントス幾何](data/track/vojta.yaml) | [Vojta 予想](data/claim/vojta-truncated-conjecture.yaml) | [射影直線上での導出をたどる](data/task/vojta-p1.yaml) |
| [G · 関数体での類似命題](data/track/function-field.yaml) | [多項式の Mason–Stothers 定理](data/claim/mason-stothers.yaml) | [Mathlib の Polynomial.abc を調べる](data/task/mathlib-polynomial-abc-audit.yaml) |
| [H · AI 支援の形式数学](data/track/ai-formalization.yaml) | [整数 abc 比較表](ABC.md#整数-abc) | [式の対応を照合する](data/task/abc-integer-correspondence.yaml) |

<!-- data:summary -->

命題 35 件、出典 99 件、依存関係 6 件、形式化 23 件、未解決の課題 16 件、試行 5 件。Navigator 独自の監査記録は **0 件**です。

<!-- /data:summary -->

[外部検査報告](data/source/sutherland-abc-verification.yaml)の対象は指定の課題ファイルです。`statement-formalized` には定理の型と未解決の命題の定義を含みます。[研究方針](RESEARCH_POLICY.md)で状態ごとの根拠を説明しています。LANA や収録対象の研究者から独立したプロジェクトです。

<a id="ja-check"></a>

### 手元で検査する

[YAML データ](data/)と[スキーマ](schemas/)は、Lean をインストールせずに検査できます。ソースのディレクトリに移動し、Python 3.13 とシェルで次のコマンドを実行します。

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
./scripts/check.sh
```

データを変更した場合は、検査前に `python3 scripts/update_readme.py` で表、図、GitHub 用の README を更新します。

データ、根拠の記載ルール、内部リンク、テストを検査します。外部の出典の内容は別に確認する必要があります。IUT の配布版との照合方法は[連携ガイド](IUT.md#compare-two-checkouts)にあります。Navigator は Git の SHA-256 形式を使っています。Git 2.30 以降で取得するか、配布アーカイブを展開してください。

[プロジェクトの文脈](PROJECT_CONTEXT.md) · [研究方針](RESEARCH_POLICY.md) · [参加方法](CONTRIBUTING.md) · [エージェント向け手順](AGENTS.md) · [ロードマップ](ROADMAP.md) · [引き継ぎ](HANDOFF.md) · [目録](INVENTORY.md) · [全体計画](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md)

<a id="contribute"></a>

### 手元の AI エージェントで参加する

[data/task/](data/task/) の未着手の課題は、1 回のセッションで扱える大きさにしてあります。各課題には、対象、完了の条件（`done_when`）、確かめ方（`verify`）が書いてあります。検査は Python だけで数秒で終わるので、どのエージェント、ハーネス、モデルでも参加できます。特定のモデルや有料サービスは前提にしていません。

1. `state` が `open` の課題を選び、[data/attempt/](data/attempt/) にある過去の試行を読んで、同じ行き止まりを繰り返さないようにします。
2. 課題 id を書いた draft PR か Issue で予約します。進捗がないまま 72 時間たつと予約は失効します。
3. エージェントには [英語の定型プロンプト](#contribute-with-your-own-ai-agent) を渡すか、自分で [AGENTS.md](AGENTS.md) に従います。
4. `./scripts/check.sh` を通し、確かめたことと確かめていないことを書いて `main` へ PR を出します。理由つきの失敗した試行も貢献です。

受け付ける貢献と受け付けないものは [CONTRIBUTING.md](CONTRIBUTING.md) にあります。IUT そのものの Lean の作業は、[関連リポジトリ](#関連リポジトリ) の研究リポジトリで受け付けていて、そちらにも予約の手順があります。

### 関連リポジトリ

[IUT Proof Explorer 日本語ガイド](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/docs/ja.md)では、2 つの評価の仮定と、Lean で確認する手順を紹介しています。[IUT 分野の読み方](IUT.md)から元の宣言に移動できます。

### ライセンス

| 部分 | ライセンス |
|---|---|
| コード（`scripts/`、`schemas/`、`tests/`、`requirements.txt` など） | [Apache-2.0](LICENSE) |
| データ（`data/`）と文書（`*.md`） | [CC BY 4.0](LICENSE-DATA) |

原論文と外部の Lean コードは各出典のライセンスに従います。[出典と帰属](NOTICE)を確認してください。引用は [CITATION.cff](CITATION.cff) を参照してください。
