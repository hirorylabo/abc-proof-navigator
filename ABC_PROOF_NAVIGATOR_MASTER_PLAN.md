# ABC Proof Navigator — Master Context & Execution Plan

> **One conjecture. Many paths.**  
> We are committed to the conjecture, not to any single approach.  
> We illuminate the paths. Mathematics determines the destination.

- Project: **ABC Proof Navigator**
- Flagship repository: `abc-proof-navigator`
- Existing research repository: `iut-proof-explorer`
- IUT upstream: `https://github.com/lana-agents/iut`
- Target: reproducible, agent-native, open-source research platform v0.1
- Intended execution model: Opus 5.5 or another capable coding agent; one bounded phase per execution
- Document baseline: 2026-12-06. External references and existing repository state must be reverified at execution time.

---

## 0. 実行方法 — 最初に読むこと

このファイルは、プロジェクトの共通コンテキストと9回分のGOALプロンプトを一体化した実装指示書である。別の設計書がなくても実行できるようにする。

### 0.1 エージェントへの共通実行指示

このファイル全体を読み込み、指定されたPhaseを**1回だけ**実行する。Phaseの指定がなければ、`HANDOFF.md` と `ROADMAP.md` を確認し、依存関係を満たす最初の未完了Phaseを選ぶ。初回で記録がなければPhase 1を実行する。

作業は調査・計画だけで終了せず、対象Phaseの実装、実際の検証、不具合修正、Gitコミット、引き継ぎ更新まで進める。手段、技術、細かな構成は任せる。既存資産と一次情報から合理的に補完し、結果を大きく変える不明点以外は質問しない。

ただし、対象Phaseの完了を越えて後続Phaseに着手しない。新しい数学的証明の発見、外部研究者からの回答、無期限の計算など、時間を予測できない成果を完了条件にしない。制約により完了できない項目は、実施した検証と残作業を記録して引き継ぐ。

### 0.2 初回に投入するプロンプト

```text
ABC_PROOF_NAVIGATOR_MASTER_PLAN.md を全文読み込み、共通方針に従って Phase 1 のみ実行してください。計画で止めず、実装・検証・Gitコミット・HANDOFF.md更新まで進めてください。対象Phaseの完了条件を満たした時点で終了し、Phase 2には進まないでください。
```

### 0.3 次回以降に投入するプロンプト

```text
ABC_PROOF_NAVIGATOR_MASTER_PLAN.md、PROJECT_CONTEXT.md、AGENTS.md、ROADMAP.md、HANDOFF.md を読み込み、現状と依存関係を確認して最初の実行可能な未完了Phaseのみ進めてください。前回の成果を再利用し、対象Phaseの実装・検証・Gitコミット・引き継ぎ更新まで完結させてください。後続Phaseには進まないでください。
```

特定Phaseを指定する場合は `Phase N のみ実行してください` と追記する。部分完了のPhaseがあれば、残作業を優先して再開する。

### 0.4 実行権限と安全境界

- 読み取り可能なローカル資産、既存Repo、関連資料を確認し、作業領域での実装・テスト・ローカルコミットを進める。
- 既存Repoの削除、履歴の破壊的変更、強制Push、既存の未コミット変更の消去は禁止する。
- Private Repoの内容は、公開許可が確認できるものだけを公開用に取り込む。Privateな履歴、秘密情報、認証情報、未公開の第三者資料を無断公開しない。
- GitHub上のRepo作成、正式なFork、Push、公開設定変更、デプロイ、外部への投稿は明示された許可と利用可能な権限の範囲で行う。公開対象・範囲が不明な場合はローカル準備と検証を続け、必要な確認だけ最後に提示する。
- 有料サービスや大規模な有償計算の利用を前提にしない。既存の権限・予算を確認できない場合は、軽量な検証に限定する。
- 実行したこと、確認したこと、未実施のことを区別する。証明やテスト結果を捏造しない。

### 0.5 各Phaseの共通終了条件

1. 対象Phaseの成果物が実際に作成・更新されている。
2. 変更範囲に見合うテスト・ビルド・データ検証を実行し、結果を記録している。
3. 既存資産・未コミット変更を保全し、対象の変更だけをGitコミットしている。コミットできない場合は理由と差分を残す。
4. `ROADMAP.md` に状態（pending / in-progress / partial / done / blocked）と根拠を記録している。
5. `HANDOFF.md` にコミット、変更点、再現コマンド、検証結果、未解決事項、次に実行すべきPhaseを記録している。
6. 対象Phaseの具体的な完了条件を満たした場合にのみ `done` とする。
7. 完了したら停止し、次のPhaseを自動実行しない。

---

## 1. Project Vision

ABC Proof Navigatorは、ABC予想へ至る複数の数学的アプローチを探索・比較・形式化・検証する、人間とAIエージェントのためのオープンソース研究基盤である。

LANAプロジェクトの理念に共感するが、IUTという特定のアプローチに固執しない。IUTが正しいことも誤っていることも前提とせず、数学的根拠によって判断する。

証明ルート、既存成果、未証明命題、論争、批判・反論、反例、失敗した研究試行を体系化し、研究者やAIが自分の関心・専門性に応じて進む方向を選べる「燈」となることを目指す。

**Vision statement (EN)**

> Inspired by LANA, ABC Proof Navigator illuminates multiple paths toward the ABC conjecture, empowering humans and AI agents to explore, formalize, verify, and contribute to mathematics without allegiance to any particular theory.

### 1.1 差別化

単なる論文リンク集、LANAのコピー、静的な目次、AIが証明したという主張の集積ではなく、以下を提供する。

- 複数の研究ルートを横断する研究地図。
- 命題単位の原論文・Leanコード・依存関係・未証明仮定の対応付け。
- 再現可能な独立形式検証と意味的監査。
- 初心者から専門家まで段階的に研究に入れる学習導線。
- 人間とAIが選択して取り組める、具体的で検証可能なResearch Task。
- 否定的結果、失敗、反例、訂正を含む研究履歴。

ABC予想の完全証明が得られなくても、研究知識・検証成果・未解決点・再現性の蓄積そのものが価値となる。

---

## 2. GitHub戦略 — Hybrid Repository Architecture

### 2.1 LANA Research Fork

Upstream: `https://github.com/lana-agents/iut`

- LANAのGitHub Fork Networkからの認知・流入。
- IUTに特化した研究とLean形式化。
- 上流の変更への追従と有益なPull Request。
- 既存の `iut-proof-explorer` の研究資産を再利用。
- README・研究成果・関連資料から独立したNavigatorへの導線を設ける。

既存Repoが正式なForkかどうかはGitHub metadataを確認する。Gitのremoteが上流を指していることや、同じコミット履歴を持つことだけで正式なForkとは判断しない。

既存RepoがPrivateまたは独立Repoである場合、既存Repoをそのまま保全し、必要に応じて別名の正式なForkを用意する。GitHub上のFork名や公開範囲は実際の状態・権限に基づいて決定する。名前競合を解消するために既存Repoを破壊しない。

### 2.2 Independent Flagship

Repository: `abc-proof-navigator`

- LANAに限らないABC研究全体の横断的な入口。
- 独立したブランドとGitHub検索からの発見可能性。
- 各研究ルートの研究データ・形式化・監査・研究タスクの共通インデックス。
- GitHub Pages等で公開可能な研究Webポータル。
- 人間・AIによる研究参加と外部OSSへの貢献。

Navigatorの研究データや主要機能を、特定の研究ルートに依存させない。

```mermaid
flowchart TD
    L["lana-agents/iut — upstream"] --> F["正式なLANA Fork"]
    E["既存 iut-proof-explorer — 保全"] --> M["公開可否・ライセンス確認済みの研究資産"]
    M --> F
    M --> N["abc-proof-navigator — 独立旗艦OSS"]
    F <-->|"相互参照・上流連携"| N
    J["Joshi ATS"] --> N
    P["Pasten"] --> N
    T["Baker / Zhang"] --> N
    A["解析的整数論・Vojta・関数体等"] --> N
    N --> U["数学者・Lean開発者・AIエージェント・初学者"]
```

※ 図は研究資産・参照関係を表す。数学的な論理的帰結を示すものではない。

### 2.3 既存研究資産

`iut-proof-explorer` の実体、Git履歴、ブランチ、研究メモ、可視化、Lean toolchain、Mathlib、検証ログを調査する。過去の研究文脈として以下を優先確認するが、ファイル名・命題名・状態の正確性は実物で検証する。

- Theorem 3.11 / Corollary 3.12
- Ind2 / Wall / Cor312VariantHolds
- 互換性条件と未証明部分
- IUTの証明監査と証明試行
- 検証済みコードと未検証コード
- 論文・研究メモ・可視化
- Git履歴、チェックポイント、上流との差分

既存成果を最初からやり直さず、再利用可能な資産を選別する。出典・ライセンス・コミット由来を記録する。公開用Repoに移せない資産は、Privateのまま参照するか、安全な要約・再実装を検討する。

---

## 3. ABC研究ランドスケープ

初期段階では次の8領域を扱う。A〜Gは数学的な研究ルートまたは関連する理論的枠組みであり、Hは横断的な形式化・検証手段として扱う。すべてを相互に独立した完全証明ルートと表現しない。

| ID | 領域 | 主な研究テーマ |
|---|---|---|
| A | IUT / LANA | 遠アーベル幾何学、Hodge theaters、Theta-link、Log-link、multiradiality、Theorem 3.11、Corollary 3.12、互換性条件 |
| B | Kirti Joshi / Arithmetic Teichmüller Spaces | Perfectoid fields、tilts/untilts、Fargues–Fontaine curve、tempered fundamental groups、Frobenius-shifting、大域的Theta体積評価、ABC/Szpiro証明主張 |
| C | Héctor Pasten / Shimura curves | 志村曲線、モジュラー形式、楕円曲線、Arakelov幾何学、Frey/Szpiro型不等式、ABC型上界 |
| D | Transcendence theory | Baker理論、対数の線形形式、Stewart–Yu、Ruiyi Zhang、準指数型評価、Lean形式化 |
| E | Analytic number theory | 例外集合、篩法、フーリエ解析、数の幾何学、Bernert・Browningら |
| F | Vojta / Diophantine geometry | Vojta予想、高さ理論、ネヴァンリンナ理論、弱いABC、数論幾何学 |
| G | Function field analogues | Mason–Stothers定理、多項式ABC、微分・関数体の手法、整数への応用可能性 |
| H | AI-assisted formal mathematics | Lean 4、Mathlib、Formal Conjectures、AIによる形式化・証明探索・独立監査、ABC-RESEARCH等 |

### 3.1 調査起点（すべて要検証）

以下はこれまでの議論で挙がった候補であり、本書の作成時に改めて存在・現在の公開状態・内容を検証したものではない。実装エージェントが一次情報を確認してから採用する。存在しない、取得できない、撤回された、または主張が異なる場合はその旨を記録し、架空の出典や成果で埋めない。

| 対象 | URL候補 |
|---|---|
| LANA upstream | https://github.com/lana-agents/iut |
| ATS IV | https://arxiv.org/abs/2403.10430 |
| ATS III | https://arxiv.org/abs/2401.13508 |
| Joshi形式化候補 | https://github.com/sfingali/joshi-abc-formalization |
| Pasten新規論文候補 | https://arxiv.org/abs/2612.02284 |
| Zhang形式化候補 | https://github.com/ryzfsu/abc-log-bound-subexponential |
| 例外集合の論文候補 | https://arxiv.org/abs/2410.12234 |
| ABC-RESEARCH候補 | https://github.com/Miyamoto-Renya/ABC-RESEARCH |
| 関連サービス候補 | https://proofxiv.org/problems/abc-conjecture-abc |

加えて、Mathlib、Formal Conjectures、Lean Blueprint、関連論文の正式版、著者の訂正、批判・反論を確認する。新たな有力研究を見つけた場合は、根拠付きで追加候補として記録する。

### 3.2 共通数学基盤

正の整数 `a, b, c` が `a + b = c`、`gcd(a,b) = 1` を満たすとき、`R = rad(abc)` とする。

ABC予想の標準的な定式化：

$$
\forall \varepsilon>0,\ \exists C_\varepsilon>0,\ \forall (a,b,c),\quad c\le C_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}.
$$

三つ組に関する正値性・互いに素・加法条件を明示すること。数学ライブラリの既存定式化がある場合は、量化・仮定・型・定数の依存性を比較して再利用する。

共通概念として、ABC triples、radical、quality、height、conductor、discriminant、elliptic curves、Szpiro conjecture、弱いABC型評価、effective bounds、exceptional sets、function field analoguesを整理する。

異なる評価式について、対数の有無、適用対象、定数依存性、漸近条件、量化の順序が異なる場合は直接比較しない。同じ予想への関連性と、厳密な数学的含意を分ける。

---

## 4. Research Policy — 数学的誠実性

### 4.1 基本原則

- 特定の理論を支持・否定するために証拠を選別しない。
- 証明主張、査読済み論文、確立済み定理、独立した数学的確認を区別する。
- Leanのビルド成功、カーネルによる証明項の受理、原命題との意味的同一性を区別する。
- 条件付き証明、未証明仮定、独自公理、`sorryAx`、命題の弱体化、空の対象・自明化によるすり抜けを調べる。
- 数学的論理と出典で評価し、研究者個人への評価にしない。
- 批判を採用する場合も対象バージョンを確認し、改訂前への批判を改訂後へ自動適用しない。
- 失敗、反例、撤回、訂正、ビルド失敗も記録する。
- 根拠のない証明完成率、成功確率、研究者ランキングは作らない。

### 4.2 ステータスモデル

一つの「証明済み」ラベルに集約しない。以下は初期語彙の例。必要に応じて拡張してよいが、意味の曖昧な併合は避ける。

| 評価軸 | ステータス例 |
|---|---|
| Publication | unknown, unpublished, preprint, peer-reviewed, revised, withdrawn |
| Mathematical claim | conjecture, proof-claimed, partial-result, conditional-result, established-theorem, disputed, refuted |
| Formalization | unknown, not-formalized, statement-formalized, partially-formalized, conditional-proof, kernel-checked, independently-reproduced |
| Semantic audit | not-audited, statement-compared, assumptions-checked, axiom-dependencies-checked, independently-reviewed |

`unknown` と `not-formalized` は区別する。後者を付けるには合理的な調査根拠が必要である。出版状態・論争・改訂情報などが同時に成立する場合は、単一値に潰さず履歴または複数の証拠として管理する。

各状態には対象の命題・版・コミット、確認日時、証拠、確認方法、確認主体、限界を記録する。

### 4.3 Lean監査の最低限

- `lean-toolchain` とMathlib依存・lockfile・外部Repoコミットを固定する。
- 実際の `lake build` 等の実行結果を保存する。
- 対象定理の `#print axioms` と必要な依存関係を確認する。
- `sorry` / `sorryAx`、独自公理、未証明定理への依存を調べる。
- 許容する標準公理と、数学的主張を肩代わりする追加公理を区別する。
- 定理の型、量化、定義、仮定、適用範囲を原論文と比較する。
- ビルド成功でも、意味的監査未完了ならその状態を明示する。
- 外部プロジェクトの自己申告を独立検証結果として転載しない。

---

## 5. Architecture — Agent-native research infrastructure

### 5.1 機械可読な正本データ

最低限、以下のエンティティを安定したIDで参照できるようにする。JSON、YAML、Markdown front matter等、構成は実装者に任せる。

| Entity | 主要情報 |
|---|---|
| Research Track | ID、日英名称、概要、数学的基盤、関連研究者、参照命題、現在の課題 |
| Claim / Theorem / Lemma / Conjecture | ID、原文命題への参照、要約、仮定、量化、関連するABC定式化、状態 |
| Source | URL/DOI/arXiv、著者、公開・改訂日、版、確認日、ライセンス、取得状態 |
| Dependency | from/to、関係種別、根拠、証明済みか条件付きか |
| Formalization | repo、commit、toolchain、ファイル・定理名、形式化状態 |
| Audit | 実行コマンド、環境、結果、依存公理、原命題との比較、限界 |
| Research Task | 対象命題、必要知識、前提、関連コード、障壁、完了条件、検証方法 |
| Research Attempt | 目的、アプローチ、変更、検証、結果、失敗理由、再現方法 |

数学的依存関係、条件付き含意、関連性、形式化対応、批判対象、改訂関係を異なるedge typeで表現する。論理的依存関係の根拠がないedgeは関連性として表示する。

Web UI、README、研究一覧、研究タスク、AI向けインデックスを可能な限り同一の正本データから生成する。データスキーマ、参照整合性、リンクを検証する。

### 5.2 推奨ディレクトリ構成

```text
abc-proof-navigator/
├── README.md
├── README.ja.md
├── ABC_PROOF_NAVIGATOR_MASTER_PLAN.md
├── PROJECT_CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── HANDOFF.md
├── RESEARCH_POLICY.md
├── CONTRIBUTING.md
├── LICENSE
├── NOTICE
├── CITATION.cff
├── CHANGELOG.md
├── foundations/
├── routes/
│   ├── iut/
│   ├── joshi-ats/
│   ├── pasten/
│   ├── transcendence/
│   ├── analytic/
│   ├── vojta/
│   ├── function-field/
│   └── ai-formalization/
├── sources/
├── schemas/
├── audits/
├── blueprint/
├── research-tasks/
├── scripts/
├── tests/
├── website/
└── .github/
    ├── workflows/
    └── ISSUE_TEMPLATE/
```

これは初期案であり、既存資産・採用技術に応じて合理的に変更できる。使わない空ディレクトリを大量に作って完成扱いにしない。

### 5.3 Lean環境

各研究ルートは必要に応じて独立したLean環境を持つ。異なるMathlibバージョンを最初から統一しない。

外部Repoの参照方法は、固定コミット参照、submodule、独立検証環境、ライセンスに適合したソース取り込みから適切な方式を選ぶ。再現性とライセンス遵守を優先する。全外部Repoを常時ビルドする重いCIは避け、軽量CIと明示的に起動する詳細監査を分ける。

### 5.4 Webポータル

- Home: ABC予想を中心とした研究地図、プロジェクト理念、研究への入口。
- Research Navigator: 自由なルート選択、概要、主要命題、到達点、未解決点、次の課題。
- Dependency Explorer: 命題単位の依存関係、条件付き含意、関連性、形式化の対応。
- Comparison: 定式化・到達点・適用範囲・証明状況の横断比較。
- Evidence: 原論文、改訂、批判・反論、Leanコード、検証ログ。
- Research Tasks: 人間・AIが選択可能な具体的な研究課題と完了条件。
- Learning Paths: 高校数学から専門的な数論・Lean研究への段階的導線。
- Search & Filters: 研究ルート、命題、監査状態等による検索・絞り込み。
- UX: 英語を国際公開の基本とし日本語対応、レスポンシブ、直接リンク、ダークモード、アクセシビリティ。

コンパス、燈、研究地図をモチーフとし、数学的理解・情報の根拠・研究参加を優先する。静的ホスティングで十分な範囲は不要なサーバーを作らない。

### 5.5 AIエージェントの参加

`AGENTS.md` から、研究の目的、現在地、研究ルート選択、過去の試行の検索、Leanセットアップ、成果提出方法を理解できるようにする。

研究タスクは対象命題・出典・前提・関連コード・障壁・完了条件・検証方法を持つ。エージェントが失敗しても、再現可能な記録を残して次の研究者が利用できるようにする。未解決の証明を無理に埋めるよう求めない。

---

## 6. Execution Roadmap — 9フェーズ

| Phase | Goal | 依存 | 対象実行での成果 |
|---|---|---|---|
| 1 | Foundation | なし | 既存資産調査、独立Repoの基盤、共通スキーマ |
| 2 | LANA Integration | 1 | 正式Fork連携、IUT資産の安全な継承 |
| 3 | Core Research Tracks | 1、2 | IUT・ATS・Pasten・超越数論の主要データ |
| 4 | Expand Research Landscape | 1（スキーマ確定） | 解析・Vojta・関数体・AI形式化の主要データ |
| 5 | Interactive Web MVP | 3、4 | 8領域を閲覧・検索できるWeb MVP |
| 6 | Advanced Navigation | 5 | 命題依存グラフ・研究タスク・学習導線 |
| 7 | Lean Verification Infrastructure | 2、3 | 共通定義、IUT代表命題の再現検証 |
| 8 | Cross-Approach Audit | 7 | ATS・Zhangの代表命題の独立監査 |
| 9 | OSS Release v0.1 | 6、8 | 統合検証、日英OSSドキュメント、公開準備 |

```mermaid
flowchart TD
    P1["1. Foundation"] --> P2["2. LANA integration"]
    P2 --> P3["3. Core research tracks"]
    P1 --> P4["4. Additional research areas"]
    P3 --> P5["5. Web MVP"]
    P4 --> P5
    P5 --> P6["6. Advanced navigation"]
    P2 --> P7["7. Lean verification"]
    P3 --> P7
    P7 --> P8["8. Cross-approach audit"]
    P6 --> P9["9. OSS release"]
    P8 --> P9
```

原則としてPhase順に実行する。共通スキーマ確定後のPhase 3・4、およびWeb系（5・6）とLean系（7・8）は、必要なら独立したブランチ・worktree・担当ファイルで並列実行できる。共通データ、`HANDOFF.md`、`ROADMAP.md` の競合を避け、マージ後に統合検証する。並列化は必須ではない。

各Phaseの作業量は通常の1回の実行を目安とした上限であり、実際のRepo規模やビルド環境によっては部分完了で引き継ぐことがある。その場合は範囲を無断で拡大せず、残タスクを小さく切る。

---

## 7. Phase 1 — Foundation

### GOAL 01 — ABC Proof Navigator Foundation

既存研究資産を保全しながら、独立Repo `abc-proof-navigator` の実装基盤を作る。今回は後続Phaseが安全に作業できる状態までを完成させる。

**実行内容**

- 利用可能なローカル環境、`iut-proof-explorer`、Git履歴、remote、ブランチ、未コミット変更、Lean環境、関連研究メモを確認する。Notion等の外部情報は利用可能かつ許可された範囲のみ確認する。
- LANAの正式Forkを併用する二層構成を決め、既存Repoとの関係、再利用可能範囲、公開可否、ライセンスの暫定一覧を作る。
- 独立した作業領域または既存のNavigator Repoに、必要な初期構造を実際に作成する。
- README、PROJECT_CONTEXT.md、AGENTS.md、ROADMAP.md、RESEARCH_POLICY.md、HANDOFF.mdを整備する。
- Research Track、Claim、Source、Dependency、Formalization、Audit、Research Task、Research Attemptの基本スキーマを定義し、最低限の整合性チェックを動作させる。
- このMaster Planを開発Repoから参照できる状態にする。既存のより新しい正本がある場合は比較し、勝手に上書きしない。

**範囲外**

大規模な数学研究、全面的なデータ入力、Webポータルの実装、全外部Lean Repoのビルド。公開権限を伴う操作は共通方針に従う。

**完了条件**

- [ ] 既存資産・Git状態・ライセンス・公開可否の棚卸しがある。
- [ ] 独立Repoの基本構造と主要ドキュメントが存在する。
- [ ] 基本スキーマと最低限のデータ検証が実行可能。
- [ ] ハイブリッドRepo戦略とPhase 2の具体的作業が明記されている。
- [ ] テスト結果、コミット、HANDOFF、ROADMAP更新が完了。

**次回:** Phase 2。

---

## 8. Phase 2 — LANA Integration & Research Asset Migration

### GOAL 02 — LANA Fork連携と既存IUT研究継承

Phase 1の棚卸しに基づき、LANAとの連携構造を確立し、既存研究を失わず再利用する。

**実行内容**

- `lana-agents/iut` と既存 `iut-proof-explorer` の実際のGit履歴、GitHub Fork metadata、remote、ブランチ、ライセンスを確認する。
- 正式Forkが既に存在すれば利用する。存在しなければ、許可・権限の範囲内で新規Forkを作成するか、作成手順とローカル作業構成を準備する。通常のcloneを正式Forkと表現しない。
- 既存のTheorem 3.11、Corollary 3.12、Ind2、Wall、Cor312VariantHolds、互換性条件の研究資産を確認する。
- 再利用可能なファイル・差分・研究メモを、由来・ライセンス・上流コミットを保って安全に取り込む。公開許可未確認のものはPrivate資産として保全する。
- IUTルートの初期インデックスを作り、LANA、Fork、既存研究、Navigatorの相互参照方式を整備する。
- upstream追従、研究ブランチ、PR作成の運用をREADMEまたは開発手順に記載する。

**範囲外**

新規数学的証明、全IUTコードの完全監査、他研究ルートの大規模な調査。既存Private Repoの公開設定変更は無断で行わない。

**完了条件**

- [ ] 上流・Fork・既存Repo・Navigatorの実際の関係が確認されている。
- [ ] 正式Forkとの連携が確立、または権限待ちの具体的な準備が完了し、未実行事項が明示されている。
- [ ] 既存研究資産の継承一覧と由来が記録されている。
- [ ] IUTルートの初期データと相互参照が利用可能。
- [ ] 取り込んだ範囲の検証、コミット、HANDOFF、ROADMAP更新が完了。

正式Fork未作成など、重要な外部操作が残る場合は `partial` または `blocked` として記録する。ローカル準備だけで外部連携完了としない。後続作業に影響しない残項目は明示のうえ分離できる。

**次回:** Phase 3。

---

## 9. Phase 3 — Core ABC Research Tracks

### GOAL 03 — 主要4研究ルートの体系化

最新の一次情報を確認し、Navigatorの中核となる4研究ルートを根拠付きの実データとして整備する。

**対象**

1. IUT / LANA
2. Kirti Joshi / Arithmetic Teichmüller Spaces
3. Héctor Pasten / Shimura curves
4. Baker / Stewart–Yu / Ruiyi Zhang / Transcendence theory

第3章のURL候補を調査起点にする。現行版、改訂、撤回、形式化の実態を確認する。

**実行内容**

- 各ルートの概要、数学的背景、主要研究者、主要論文、ABC予想との関係を記述する。
- 各ルートについて最重要命題・主張を原則3件程度まで選び、正確な出典、版、仮定、到達点、未解決部分を記録する。
- 批判・反論がある場合は対象版と根拠を対応付ける。
- Leanコードが存在する場合はRepo・コミット・関連命題・公開された検証状況を記録する。実際に独立検証していない場合はその旨を表示する。
- それぞれについて、次に取り組める具体的な研究タスクを少なくとも1件記録する。
- 根拠のある論理的依存関係と、単なる研究上の関連性を区別する。

**範囲外**

論文全文の形式化、新規定理の証明、外部Lean Repoの完全ビルド、網羅的な全関連論文の収集。追加調査候補はバックログへ送る。

**完了条件**

- [ ] 4ルートの主要データが共通スキーマに適合している。
- [ ] 重要命題・出典・状態・課題が根拠付きで登録されている。
- [ ] 未確認リンク・未検証の主張・情報不足を隠していない。
- [ ] データ検証と参照整合性テストが通る。
- [ ] コミット、HANDOFF、ROADMAP更新が完了。

**次回:** Phase 4。

---

## 10. Phase 4 — Expand the ABC Research Landscape

### GOAL 04 — 追加4領域の体系化と横断比較

主要ルートと同じ研究データ形式を使って、残る4領域を調査・実装する。

**対象**

- Analytic Number Theory：Bernert、Browningらの例外集合評価、篩法。
- Vojta Conjectures：高さ理論、数論幾何学、ネヴァンリンナ理論。
- Function Field Analogues：Mason–Stothers theorem、多項式ABC、整数への応用。
- AI-assisted Formal Mathematics：Lean、Formal Conjectures、AIによる形式化・証明探索、ABC-RESEARCH候補。

**実行内容**

- 第3章の候補を含む一次情報から、各領域の概要、重要命題・主張を原則3件程度まで整理する。
- 出典、証明状況、形式化状況、ABC予想との関係、未解決点、研究タスクを登録する。
- AIによる形式化・監査は、数学的証明ルートと区別した横断的な機能として扱う。
- 8領域の比較に必要なメタデータを整備する。Phase 3が未完了の場合は、4領域の追加までを完成させ、8領域の統合比較をマージ後の明示的な残タスクとする。
- 式の適用範囲、定数、量化、対数の有無を確認し、比較できない結果を強弱順に並べない。

**範囲外**

新規数学的証明、全関連研究の網羅、すべてのAI形式化の独立監査。

**完了条件**

- [ ] 追加4領域の根拠付きデータが共通スキーマに適合する。
- [ ] 各領域に最重要命題・出典・状態・研究課題がある。
- [ ] 8領域を統合比較できる、またはマージ後の残タスクが明示されている。
- [ ] データ検証、出典確認、参照整合性確認が完了。
- [ ] コミット、HANDOFF、ROADMAP更新が完了。

**次回:** Phase 5。Phase 3・4のデータが統合されていることを確認する。

---

## 11. Phase 5 — Interactive Web MVP

### GOAL 05 — 実際に動作する研究Navigator

整備済みの研究データを正本として、GitHub Pages等で公開可能なWebポータルのMVPを実装する。

**必須機能**

- ABC Proof Navigator / One conjecture. Many paths. のブランドとプロジェクト理念。
- 8研究領域の全体地図とルート選択。
- 各ルートの概要、主要命題、到達点、未解決事項、次の研究課題。
- 原論文・Leanコード・GitHubへの根拠付きリンク。
- 研究アプローチの比較、基本検索・フィルタ。
- 出版、数学的主張、形式化、監査状態を区別した表示。
- デスクトップ・モバイルに対応した読みやすいUI。

**実装方針**

静的ホスティング、軽量、保守可能な構成を優先する。技術選定は既存環境と実装のしやすさで判断する。Web用のデータを手で二重管理せず、正本から生成・参照する。架空のダミーデータを実績として表示しない。

**範囲外**

高度な命題依存グラフ、完全な日英切替、充実した学習導線、独立Lean監査。基本MVPに集中する。

**完了条件**

- [ ] 開発環境でWebサイトが起動する。
- [ ] 本番用ビルドが成功する。
- [ ] 8領域の実データを閲覧し、検索・フィルタ・リンクを利用できる。
- [ ] 状態表示が正本データと一致する。
- [ ] 実際のブラウザまたは利用可能なUI検証手段で主要操作・モバイル表示を確認する。実行できない検証は明記する。
- [ ] テスト、コミット、HANDOFF、ROADMAP更新が完了。

**次回:** Phase 6。または独立した作業領域でPhase 7。

---

## 12. Phase 6 — Advanced Navigation & Agent-Native Research

### GOAL 06 — 高度な可視化・研究参加機能

Web MVPを、研究者とAIが次の研究方向を選択できるNavigatorに発展させる。

**実行内容**

- 命題・補題単位の詳細ページと直接リンクを実装する。
- 既存研究データの範囲で、数学的依存関係・条件付き含意・関連性を区別したインタラクティブグラフを実装する。
- 研究ルートのボトルネック、未証明仮定、形式化・監査状態の絞り込みを追加する。
- Research Taskを選択し、前提・対象命題・関連コード・完了条件・検証方法へ移動できるようにする。
- 高校数学から専門的な数論・Leanへ進める学習導線を、少なくとも基本コースとルート別入口として実装する。
- 主要UI・主要ルート概要の日英切替、ダークモード、キーボード操作・コントラスト等を改善する。
- AGENTS.md、研究結果テンプレート、失敗記録テンプレートを整備し、エージェントが既存試行を確認して研究を開始できるようにする。
- 必要に応じてLean Blueprintなど既存OSSを再利用する。

**範囲外**

すべての論文・補題のグラフ化、全文翻訳、数学的な新規証明、全世界の研究動向のリアルタイム監視。

**完了条件**

- [ ] 命題詳細・依存グラフ・直接リンク・フィルタが動作する。
- [ ] Research Taskと学習導線が実データに接続される。
- [ ] 主要UIの日英切替とダークモードが利用可能。
- [ ] AGENTS.mdから少なくとも1件の研究タスクを特定し、再現手順へ到達できる。
- [ ] UI操作・主要テスト・ビルドの検証と、コミット、HANDOFF、ROADMAP更新が完了。

**次回:** Phase 7（未完了の場合）。

---

## 13. Phase 7 — Lean Verification Infrastructure

### GOAL 07 — 共通Lean基盤とIUT代表命題の再現検証

既存IUT資産を再利用して、各研究ルートの形式化を独立監査できる最小限の再現可能な基盤を作る。

**実行内容**

- ABC三つ組、radical、ABC予想の共通定義と、必要なquality等の関連定義を整理・形式化する。Mathlib・Formal Conjecturesの既存定義を優先する。
- 共通定式化の正値性、加法条件、互いに素、量化・定数依存性を確認する。
- IUTの上流コミット、既存研究コード、Lean toolchain、Mathlibを確認して固定する。
- `lake build`、対象定理の `#print axioms`、`sorryAx`・独自公理・未証明依存の監査を再現可能なスクリプトまたは手順にする。
- IUTルートから代表的な命題を1〜3件選び、実際にビルド・公理依存・命題対応を検証する。対象数は資源と依存関係に合わせて限定する。
- 監査結果を機械可読データとして保存し、Webに正しい状態として反映する。
- 軽量なCIと必要時に実行する詳細監査を分離する。

**範囲外**

Corollary 3.12の未解決部分の新規証明、LANA全体の完全な数学的監査、全外部Repoのビルド、異なるLeanバージョンの完全統合。

**完了条件**

- [ ] 共通ABC定義と参照元が整理されている。
- [ ] 固定された環境で検証手順を実行できる。
- [ ] 代表IUT命題について実際のビルド・公理依存・意味的確認の結果が記録されている。
- [ ] 条件付き・未証明・検証不能の状態を明示し、Webと監査データが一致する。
- [ ] 検証スクリプト、ログ、テスト、コミット、HANDOFF、ROADMAP更新が完了。

資源制約により対象命題をビルドできない場合は、具体的な失敗ログと再現手順を残し、完了を偽らない。

**次回:** Phase 8。

---

## 14. Phase 8 — Cross-Approach Formal Proof Audit

### GOAL 08 — IUT以外の形式化プロジェクトの独立監査

Phase 7の検証基盤を利用し、ATSとZhangの主要な形式化主張を、数学的・技術的に独立検証する。

**優先対象（実在・公開状態から要確認）**

1. `https://github.com/sfingali/joshi-abc-formalization`
2. `https://github.com/ryzfsu/abc-log-bound-subexponential`

**実行内容**

- 各Repoの実在、最新状態、原論文、ライセンス、toolchain、依存関係を確認し、固定コミットで検証する。
- 各Repoの代表的な定理を原則1〜2件選定する。主要主張の依存関係が巨大な場合は、実行できる最小限の対象に絞る。
- ビルド、`#print axioms`、`sorryAx`、独自公理、未証明仮定を調べる。
- 原論文とLean定理の型・仮定・量化・適用範囲を比較する。形式証明が存在しても原命題と同じ意味かを確認する。
- ATSの局所・大域評価、Frobenius-shifting、Theta体積評価等は、実際の対象論文・コードに存在する場合に限り、主要な障壁として記録する。
- Zhangの上界についても実際の定理を確認し、過去の説明をそのまま事実扱いしない。
- IUTと他ルートの数学的な関連・相違を根拠付きで整理し、監査データとWeb状態を更新する。
- 具体的な次のLean研究タスクを作成する。

**範囲外**

2プロジェクトの全面的な証明監査、未解決命題の強制的な証明、すべての外部プロジェクトのビルド。ABC-RESEARCH等の追加調査はバックログ化を基本とし、余力がある場合もPhaseの完了を遅らせない。

**完了条件**

- [ ] 2対象の取得可否・バージョン・主張・ライセンスが確認されている。
- [ ] 利用可能な対象の代表命題を独立検証し、実行ログと意味的監査結果を残している。
- [ ] 取得不能・ビルド失敗・計算資源不足・未検証を明確に区別している。
- [ ] 検証結果がNavigatorのデータ・Web状態に反映されている。
- [ ] 再現手順、次の研究課題、コミット、HANDOFF、ROADMAP更新が完了。

対象Repoが存在しない場合は架空の監査を行わず、その理由を示し、一次情報で確認できる代替候補を検討する。必要な独立検証を実施できない場合は `partial` とする。

**次回:** Phase 9。Web側のPhase 6完了を確認する。

---

## 15. Phase 9 — OSS Release v0.1

### GOAL 09 — 公開可能なABC Proof Navigator v0.1

各Phaseの成果を統合し、実際に利用できるOSS研究基盤としてv0.1を完成させる。

**最終確認項目**

- 独立NavigatorとLANA Forkの連携、既存IUT資産の保全、由来・ライセンス。
- 8領域のデータ、出典、対象版、数学的主張、依存関係、未検証状態。
- Webのナビゲーション、命題詳細、比較、検索・フィルタ、依存グラフ、研究タスク、学習導線。
- Lean検証スクリプト、実行ログ、監査データとWeb状態の一致。
- 英語・日本語README、PROJECT_CONTEXT、AGENTS、CONTRIBUTING、RESEARCH_POLICY。
- LICENSE、NOTICE、CITATION.cff、第三者ライセンス、出典管理。
- Roadmap、Issue・PRテンプレート、研究結果・失敗記録・監査テンプレート。
- GitHub Actions、データ検証、内部リンク検証、Webデプロイ設定。
- 秘密情報、Private資産の無断公開、架空の検証結果が含まれないこと。

**実行内容**

可能な範囲でクリーン環境からの再現、Web本番ビルド、主要ブラウザ操作、データ検証、軽量CI相当のテスト、代表Lean検証を実行する。既存の失敗や制約を隠さず、リリースを妨げる不具合を修正する。

GitHub説明文・Topics・リリースノート・公開手順を整備する。外部公開・Push・GitHub上のrelease・デプロイは許可範囲内で実行する。未公開であれば `release-ready` と `published` を区別する。

**範囲外**

ABC予想の新規完全証明、すべての外部論文の形式化、OSSのスター数目標、研究者の賛同獲得。外部の反応を完了条件にしない。

**完了条件**

- [ ] v0.1で提供する8領域の研究地図と主要機能が動作する。
- [ ] 数学的証拠と監査状態が正確に表示される。
- [ ] 既存資産・ライセンス・公開範囲の確認が完了する。
- [ ] 主要ビルド、テスト、再現手順が検証済み。
- [ ] OSS公開文書と研究参加導線が完成する。
- [ ] リリースノート、既知の制約、コミット、最終HANDOFFがある。
- [ ] 公開状態・URL・CI状態・未実施の外部操作が正確に記録される。

**次回:** 必要に応じてv0.2の研究バックログを別実行として計画する。v0.1の完了を理由にABC予想が証明されたと主張しない。

---

## 16. HANDOFF.md — 共通テンプレート

毎回、以下の情報を最新状態へ更新する。長いログは `audits/` または適切な場所に保存し、HANDOFFから参照する。複数の作業ブランチがある場合は合流後に状態を統合する。

```markdown
# ABC Proof Navigator — Handoff

## Current state
- Updated at:
- Phase:
- Status: pending | in-progress | partial | done | blocked
- Repository / working directory:
- Branch:
- Commit(s):
- Upstream references:
- Public/private status:

## Goal and scope
- Goal of this execution:
- Scope completed:
- Explicitly out of scope:

## Changes
- Implemented features / datasets:
- Files added or changed:
- Reused research assets and provenance:
- Decisions and rationale:

## Verification
| Check | Command or method | Result | Evidence / log |
|---|---|---|---|

## Mathematical evidence
- Verified claims and exact versions:
- Author-reported but not independently verified claims:
- Conditional results / open assumptions:
- Known limitations / failed attempts:

## Remaining work and blockers
- Incomplete acceptance criteria:
- Access / budget / publication constraints:
- Reproduction steps for failures:

## Next execution
- Recommended next phase or remaining bounded task:
- Dependencies:
- Exact starting command or instruction:
- Files to read first:
```

---

## 17. ROADMAP.md — 共通進捗管理

初期状態。各Phase終了時に実績を反映する。ここにあるチェックは実行前のテンプレートであり、完了実績ではない。

- [ ] Phase 1 — Foundation
- [ ] Phase 2 — LANA Integration & Research Asset Migration
- [ ] Phase 3 — Core ABC Research Tracks
- [ ] Phase 4 — Expand the ABC Research Landscape
- [ ] Phase 5 — Interactive Web MVP
- [ ] Phase 6 — Advanced Navigation & Agent-Native Research
- [ ] Phase 7 — Lean Verification Infrastructure
- [ ] Phase 8 — Cross-Approach Formal Proof Audit
- [ ] Phase 9 — OSS Release v0.1

Phaseごとに状態、コミット、検証根拠、残タスクを追記する。部分完了はチェック済みにせず、完了条件との対応を保持する。

---

## 18. OSS Growth Strategy

LANAのFork Networkを活かしつつ、LANAだけに認知を依存させない。以下を長期的な流入・貢献経路とする。

- LANA：有益なFork、上流貢献、研究成果の相互参照。
- ATS・Pasten・Zhang等：原論文と形式化の正確な対応、独立再現監査、必要に応じて上流へ貢献。
- Lean・Mathlib：再利用可能な定義・補題・検証ツール、Blueprint。
- AI for Mathematics：エージェントが実行可能な明確な研究タスクと失敗記録。
- GitHub：明確な名称、英語README、関連Topics、再現性のあるコード。
- 日本語・英語の教育資料：高校数学から最先端研究までの学習導線。

参考Topics: `abc-conjecture`, `lean4`, `formal-verification`, `number-theory`, `ai-for-math`, `iut`。

スター数や話題性そのものを目的とした宣伝は行わない。数学的に正確で、再利用・検証・研究参加できる成果を公開することで認知を獲得する。外部コミュニティへの投稿やPR提出は許可範囲内で行う。

---

## 19. Final Definition of Success

v0.1で目指すのは、ABC予想の新しい完全証明ではない。以下を実現した研究基盤である。

- 多様な研究アプローチの全体像を把握できる。
- 根拠付きで数学的な到達点と未解決点を区別できる。
- 人間とAIが自分の研究ルートと具体的な研究タスクを選択できる。
- 代表的なLean検証を第三者が再現できる。
- 検証失敗や数学的な障壁を共有できる。
- 新規研究ルート、命題、監査、研究試行を追加できる。
- LANAとの連携と独立したOSSとしての価値を両立できる。

各実行の最終報告は日本語で、対象Phaseの達成状況、実装成果、コミット、検証結果、Repo・Web URL（実在・公開状態を確認できた場合）、未解決事項、次回の具体的作業を簡潔に提示する。権限や資源によって実行できなかった操作、判断した設計変更も明示する。

**ABC Proof Navigator — One conjecture. Many paths.**

**Build a real, agent-native, open-source mathematical research platform.**
