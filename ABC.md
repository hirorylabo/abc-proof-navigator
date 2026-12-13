# Integer abc across three sources · 整数 abc の原典比較

[English](#integer-abc) · [日本語](#整数-abc) · [Track H](data/track/ai-formalization.yaml) · [README](README.md)

## Integer abc

**13 December 2026 JST.** Navigator (Codex) read public source text and selected logs. Track H compares
how different approaches can be checked. No Lean run or semantic audit was performed here.

For positive integers `a,b,c` with `a+b=c` and `gcd(a,b)=1`, let `R=rad(abc)` be the product of distinct prime divisors.
Both questions quantify over **every real ε > 0**.

| Start here | What to look for | Compare next |
|---|---|---|
| [Uniform bound](data/claim/abc-conjecture.yaml) | Is there one `Cε > 0` for all triples with `c ≤ Cε · R^(1+ε)`? Existence gives no algorithm. | [OpenAI definition][basic] · [Explorer definition][class] · [Alpöge archive][tar] |
| [Finite exceptions](data/claim/abc-finiteness.yaml) | Are there finitely many triples with `R^(1+ε) < c`? Equality is excluded. No multiplier appears. | [Formal Conjectures][fc] · [OpenAI declaration][finite] · [Explorer target][solution] |

**Comparing the wording.** Positive `a,b` force `c>0`. Pairwise coprimality of the set `{a,b,c}` also works when
`a=b`. Since `a<c` we can test `gcd(a,c)=gcd(a,b)`, and the converse uses the same identity for both summands.
A bound valid at `(1,1,2)` forces its multiplier to be positive. Adding one makes a weak bound strict since
`R≥2`. With a bound at `ε/2`, each exception has `R^(ε/2) < C`, bounding `R` and then `c`.
In reverse take `max(1,M)` with `M` bounding the exceptional `c` values, using zero for an empty set.
These are reading aids. The [local Lean lemmas][coprime] and [local equivalence][iff] have specific endpoints.
`abc_formulation` links records for comparison. [Check the conversions across projects](data/task/abc-integer-correspondence.yaml).

### OpenAI · paper, specifications and implementation

[Release history, 12 December][history] · [11 December preprint](data/source/openai-abc-paper.yaml) · [Family 383][scope] · [Specifications](data/source/openai-abc-challenge.yaml) · [Code](data/source/openai-math.yaml) · [Claim](data/claim/openai-abc.yaml)

At `0a7d702ba75db81ba09de7600adeefcd637588c1` the [ClassicalABC file][challenge] gives three targets with placeholder
bodies. The corresponding declarations in `OAI.NumberTheory.ABC` have bodies in `Main.lean`.
The [original community statements][fc] also have placeholders. With the relevant definitions in view,
the signatures in the challenge and implementation match as text. The paper makes a more specific
claim about the size of the bound.

| Object | What the source says | Evidence and limit |
|---|---|---|
| [The abc conjecture][pdf], [Theorem A (1.1)][thma] | `c ≤ max(T, R^(1+ε))` with `T=tow₆(10¹⁵(1+⌈1/ε⌉))`. Start at the argument and apply `x ↦ 2^x` six times. This also gives a positive multiplier T. | [§13.2][search] cites a companion Vojta argument and uses a separate search limit for the least multiplier at rational ε. [Trace the bounds](data/task/openai-abc-correspondence.yaml). |
| [Uniform bound](data/formalization/openai-abc-bound.yaml) | [`Conjecture`][basic] has `0<K`, coprime summands and `≤`. [`abc.variants.lt_constant_mul`][bound] uses pairwise coprimality and `<` with `∃ K` before the triples, no explicit positivity clause. | The implementation supplies [`finite_obstruction`][obstruction] to the reduction and increases the witness by one. No algorithm in this signature. [External log][class-log]. |
| [Finite exceptions](data/formalization/openai-abc.yaml) | [`OAI.NumberTheory.ABC.abc`][finite] has exactly the strict excess test above, with positive naturals and set pairwise coprimality. | Uses the bound at `ε/2`. [External targets][targets] and [log][class-log]. No extra premise in the signature. |
| [Quality](data/formalization/openai-abc-quality.yaml) | [`abc.variants.quality`][quality] gives finiteness for `log c / log R > 1+ε` on the same triples. | Uses inclusion in the exceptional set. [External log][class-log]. No new explicit bound. |
| [EffectiveABC][effective] | An explicit `cutoff ε` works with `≤` for real ε. For `ε=p/q>0`, primitive recursive functions give maximizers, the optimum to power q and dyadic approximations. | [External log][eff-log]. The search uses `c < cutoff ε`. The paper uses `c ≤ Bε`. The cutoff also differs in form from T. Correspondence is open. |
| [SharpHigherABC][higher] | Number fields, nonzero entries summing to zero, bounded relative degree of coordinate ratios, outside an exceptional hypersurface (polynomial 1 for triples). | [External log][high-log]. No identification with the integer target or the paper's Theorem B on moving binary forms. |
| [MinimalFourTermException][four] | A smallest closed exceptional locus for a real radical coefficient above one, with curve equations computable at rational coefficients above one. | [Lake][four-log] and [standalone][four-stand] Comparators rejected this pair. Inspect the [auxiliary terms][terms] separately from the integer case. |

**What was checked externally?** [Andrew V. Sutherland][drew] reports [checks at MIT][mit] on the four specifications
above (12 December, 21:39 UTC). Both `lake comparator` (Lean 4.36.0) and standalone Comparator 4.34.0
(Lean 4.34.1) return 0 for [ClassicalABC][class-stand], [EffectiveABC][eff-stand] and [SharpHigherABC][high-stand].
Both return 1 for the four-term target. The report attributes this to different proof terms for the same auxiliary
proposition `instIsPrimePolyIdeal`. [con-leche][leche] and [con-ron][ron] accepted the statement comparison.
A Comparator can stop on the first difference.

The [timeline][timeline] reports 1,189 modules replayed by each of [leanchecker][replay] and [lean4lean][l4l] on 4.34.1.
The [4.36 export reader][cannot] could not read the 4.34 exports. [Eleven target entries][axioms] list
`propext`, `Classical.choice` and `Quot.sound`. The timeline says 10/11, whereas the report and individual entries give 11/11.
The four-term entry spans multiple lines. The reason for the summary difference is unconfirmed.
Navigator matched the four [challenge files][hashes] byte for byte
and read logs. [External evidence](data/source/sutherland-abc-verification.yaml) leaves the
[paper-to-code comparison](data/task/openai-abc-correspondence.yaml) open.

### Levent Alpöge and a collaborator · Claude-assisted announcement

[Alpöge's post][x] on 7 December UTC (8 December JST) attributes the work to himself and a then unnamed
collaborator using Claude. Item 1 concerns number fields. The exact integer formula comes from the
[statement archive][tar]. This records the researchers' announcement. No corporate announcement is attributed.

| File inside [the archive](data/source/alpoge-statements-only.yaml) | Scope | What remains |
|---|---|---|
| [AbcInequalityRationals.lean][tar] 15–18, 28–30, 40, 46–49 | [`AbcStatement.AbcInequality`](data/claim/alpoge-abc-rationals.yaml) uses positive coprime summands and `≤`. For each `n∈ℕ`, `ε=1/(n+1)` and `K=tower 3 (12*n+90)`, a positive integer computed from n by three iterations of `x ↦ 2^x`. | No direct quantification over arbitrary positive real ε or exceptional sets. Given ε one could choose `1/(n+1) ≤ ε` and use `R≥2`. [Check this step](data/task/abc-integer-correspondence.yaml). |
| [AbcInequalityFields.lean][tar] 17–21, 45–47, 57–87 | `Statement` combines three bounds for `x≠0,1` in number fields using normalized logarithmic height, log radical, degree and discriminant. | [Check the degree-dependent constants](data/task/alpoge-abc-followup.yaml). |
| [AbcInequalityRelative.lean][tar] 14–28, 35–70 | `Statement` combines a relative bound for extensions `F/k` of degree r with two all-degree slope bounds for `x≠0,1`. | [Check the base-field terms](data/task/alpoge-abc-followup.yaml) before any specialization. |

In all three files the final `theorem statement` ends in `sorry` (lines 49, 87 and 70 respectively).
We read these three of 41 Lean files as text without execution. [Look for a version with proof bodies](data/task/alpoge-abc-followup.yaml).
The archive is identified by SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`.
The [post](data/source/x-alpoge-2026-12-07.yaml) and [ITmedia via Yahoo](data/source/itmedia-alpoge-2026-12-08.yaml)
were readable. [MLQ](data/source/mlq-alpoge-2026-12-08.yaml) returned HTTP 403 on recheck.
[H](data/track/ai-formalization.yaml) retains the narrower 8 December reading.

### IUT Proof Explorer · LANA

[Explorer pin](data/source/hirorylabo-iut-proof-explorer.yaml) `e6f465051011b4cd93c0094abeaf7fa24314cc9c` · [LANA baseline][lana]

| Source | Scope | What remains |
|---|---|---|
| [`Iut.classicalABC_iff_abc`][iff] · [record](data/formalization/iut-classical-abc-iff-finiteness.yaml) | [`Iut.ClassicalABC`][class] ↔ [`FormalConjecturesABC.abc`][local]. The left uses `≤` and a real C depending on ε with no positivity clause. The right has finite exceptions. | This [local equivalence](data/claim/iut-classical-abc-iff-finiteness.yaml) requires no IUT premise and supplies neither side by itself. [Check cross-project correspondence](data/task/abc-integer-correspondence.yaml). |
| [`Iut.abc_of_cor312Variant`][solution] · [record](data/formalization/iut-variant-to-abc.yaml) | `Iut.Cor312VariantHolds → _root_.ABC`. The conclusion is the finite-set definition, distinct from `Iut.ABC`. | [The premise][premise] ranges over every `D : InitialThetaData.{0}` and **remains open**. [Conditional claim](data/claim/iut-variant-to-abc.yaml) · [Check the premise](data/task/abc-integer-correspondence.yaml). |
| [P8(c)][p8] steps 1–3 | For finite extensions of ℚₚ the source [relates two Ism definitions][step1], [maps each additive subgroup `pⁿ𝓘_K ⊆ N ⊆ 𝓘_K` into itself][step2] and [gives ℚₚ-linearity on the field][step3]. | [Step 4](data/task/iut-p8.yaml) needs a map on each factor. |
| [P8(c) step 4][factor] and [the gap][gap] | `IsmFactorStatement` asks for an induced factor automorphism with `OpenStable`. `GapIsmStatement` asks for zero gap for the image family. | Both are definitions of open propositions. [Compare the fixed-coordinate result][fixed] before using a [different family](IUT.md). |

An external abc result does not establish the [premise](data/claim/iut-cor312-variant.yaml), `Wall`, `SSIneq` or the validity of IUT.

### Reading limits

Source retrieval, publication, mathematical attribution, formalization and semantic review have separate meanings.
The two new `proof-claimed` entries report authors' claims. The indexed declarations remain `statement-formalized`.
Navigator has **0 audits**. The preprint reading covered pp. 1–3 and 59–60 and the corresponding TeX, without
checking the full argument. No correction or withdrawal was found in the release history, paper directory or
author pages inspected. Replies and later versions are outside this snapshot. The [Explorer changes since the pin][delta]
affect documentation. [LANA main][upstream] was compared on four files as detailed in the source record.

---

## 整数 abc

**2026年12月13日（日本時間）確認。** Navigator の Codex が公開原典と外部検査ログの該当箇所を読みました。
H は各経路に共通の検証手段を扱います。今回、Lean の実行や意味の監査は行っていません。

正整数 `a,b,c` が `a+b=c` と `gcd(a,b)=1` を満たすとします。`R=rad(abc)` は積 abc を割る相異なる素数の積です。
どちらの問いも **任意の実数 ε > 0** について考えます。

| 入口 | 確かめること | 原典で比べる |
|---|---|---|
| [定数上界形](data/claim/abc-conjecture.yaml) | すべての三つ組に共通の `Cε > 0` が存在し、`c ≤ Cε · R^(1+ε)` が成り立つか。存在だけでは計算法は得られません。 | [OpenAI の定義][basic] · [Explorer の定義][class] · [Alpöge 氏の配布物][tar] |
| [有限例外形](data/claim/abc-finiteness.yaml) | `R^(1+ε) < c` となる三つ組は有限個か。等号は含まず、定数倍の指定もありません。 | [Formal Conjectures][fc] · [OpenAI の宣言][finite] · [Explorer の結論][solution] |

**式を文章で照合すると**、`a,b` が正なら `c>0` です。集合 `{a,b,c}` の相異なる要素ごとに互いに素とする条件は、
`a=b` でも使えます。`a<c` なので `gcd(a,c)=gcd(a,b)` を使え、逆向きには両方の加数に同じ性質を使います。
`(1,1,2)` でも成り立つ上界なら定数は正で、`R≥2` なので定数に 1 を足せば不等号を厳密にできます。
`ε/2` での上界を使うと、例外では `R^(ε/2) < C` となり、R と c が順に抑えられます。
逆向きには例外の c の上界 M を使い `max(1,M)` とします。例外がなければ M は 0 で十分です。
[補題][coprime]と[同値の宣言][iff]が対象とするのは Explorer 内の定義です。
`abc_formulation` は比較用の参照です。[プロジェクト間の対応を点検する](data/task/abc-integer-correspondence.yaml)。

### OpenAI の論文、課題仕様、実装

[12月12日の発表履歴][history] · [12月11日版の論文](data/source/openai-abc-paper.yaml) · [分野 383][scope] · [仕様](data/source/openai-abc-challenge.yaml) · [実装](data/source/openai-math.yaml) · [主張](data/claim/openai-abc.yaml)

固定版 `0a7d702ba75db81ba09de7600adeefcd637588c1` の [ClassicalABC][challenge] は3件の課題を置き、証明欄を空けています。
`OAI.NumberTheory.ABC` の対応する3宣言には `Main.lean` 側に本体があります。[Formal Conjectures の原文][fc]も証明欄は未充足です。
関係する定義と3宣言の型は、課題と実装でテキストが一致しました。論文はさらに上界の大きさを指定します。

| 対象 | 原典にある内容 | 根拠と限界 |
|---|---|---|
| [The abc conjecture][pdf] の[定理 A (1.1)][thma] | `T=tow₆(10¹⁵(1+⌈1/ε⌉))` として `c ≤ max(T, R^(1+ε))`。引数に `x ↦ 2^x` を6回施した T は正の乗数としても使えます。 | [第13.2節][search]は関連論文の Vojta の議論を参照し、有理数 ε で最小の定数を探す際には別の上限を使います。[上限を照合する](data/task/openai-abc-correspondence.yaml)。 |
| [定数上界形](data/formalization/openai-abc-bound.yaml) | [`Conjecture`][basic] は `0<K`、加数の互いに素、`≤` を明記。[`abc.variants.lt_constant_mul`][bound] は集合の各対で互いに素、`<` を使い、三つ組より先に `∃ K` を置きます。正値の明記はありません。 | 実装は [`finite_obstruction`][obstruction] を引数に渡し、得た定数に 1 を足します。型に計算法の指定はありません。[外部ログ][class-log]。 |
| [有限例外形](data/formalization/openai-abc.yaml) | [`OAI.NumberTheory.ABC.abc`][finite] は正の自然数と集合の各対の互いに素を条件に、上の厳密な超過を使います。 | `ε/2` の上界を使用。公開型には追加の前提がありません。[外部の対象一覧][targets]と[ログ][class-log]。 |
| [quality](data/formalization/openai-abc-quality.yaml) | [`abc.variants.quality`][quality] は同じ条件で `log c / log R > 1+ε` となる三つ組の有限性を述べます。 | 例外集合への包含を使用。新たな明示定数はありません。[外部ログ][class-log]。 |
| [EffectiveABC][effective] | 実数 ε に対する `≤` の明示定数は `cutoff ε`。`ε=p/q>0` では全最大化三つ組、最適値の q 乗と二進近似に原始再帰関数を指定します。 | [外部ログ][eff-log]。探索範囲は `c < cutoff ε`、論文では `c ≤ Bε`。T とも式が異なり、対応は未確認です。 |
| [SharpHigherABC][higher] | 数体上で全項が非零、総和が零、座標比の相対次数に上限があり、例外超曲面の外にある列を扱います。三項なら多項式は 1 です。 | [外部ログ][high-log]。整数版や、動く二変数形式を扱う論文の定理 B との同一視はしていません。 |
| [MinimalFourTermException][four] | 根基の係数が 1 を超える実数の場合の最小の閉例外集合と、1 を超える有理数の場合の曲線方程式の計算可能性を扱います。 | [Lake 版][four-log] と[単体版][four-stand]がともに不一致を報告。整数版と分けて[補助命題の証明項][terms]を確認できます。 |

**外部検査の範囲。** [Andrew V. Sutherland 氏][drew]による [MIT の報告][mit]（12月12日 21:39 UTC）の対象は上の4課題です。
`lake comparator`（Lean 4.36.0）と単体の Comparator 4.34.0（Lean 4.34.1）は
[ClassicalABC][class-stand]、[EffectiveABC][eff-stand]、[SharpHigherABC][high-stand] でともに終了値 0、四項版ではともに 1 です。
報告では同じ補助命題 `instIsPrimePolyIdeal` の証明項が異なると説明しています。
[con-leche][leche] と [con-ron][ron] は命題の照合を通過させています。Comparator は最初の差で止まり得ます。

[実行記録][timeline]では 4.34.1 の [leanchecker][replay] と [lean4lean][l4l] が各 1,189 モジュールを再検査しました。
別の [4.36 付属版][cannot] は 4.34 の出力を読み込めませんでした。[11 宣言の公理ログ][axioms]には
`propext`、`Classical.choice`、`Quot.sound` が並びます。時系列の要約は 10/11、報告本文と個別記録は 11/11 です。
四項版の記載だけが複数行にわたります。集計差の理由は未確認です。
Navigator は[課題4ファイル][hashes]のバイト一致とログを確認しました。
[外部検査の記録](data/source/sutherland-abc-verification.yaml)とは別に、[論文との意味の対応](data/task/openai-abc-correspondence.yaml)が未確認です。

### Levent Alpöge 氏と共同研究者による Claude 利用の発表

[Alpöge 氏の投稿][x]（12月7日 UTC、日本時間8日）では、本人と当時匿名の共同研究者が Claude を利用したと述べています。
第1項は数体上の話で、整数版の具体式は[命題の配布物][tar]にあります。研究者による発表として収録し、企業の公式発表とは扱っていません。

| [配布物](data/source/alpoge-statements-only.yaml)のファイル | 対象 | 残る確認 |
|---|---|---|
| [AbcInequalityRationals.lean][tar] 15–18、28–30、40、46–49 行 | [`AbcStatement.AbcInequality`](data/claim/alpoge-abc-rationals.yaml) は互いに素な正の加数と `≤` を使います。各 `n∈ℕ` について `ε=1/(n+1)`、`K=tower 3 (12*n+90)`。n の式に `x ↦ 2^x` を3回施せば計算できる正整数です。 | 任意の正の実数 ε や例外の有限性は直接量化していません。与えた ε に対して `1/(n+1) ≤ ε` を選び `R≥2` を使えます。[この段階を点検する](data/task/abc-integer-correspondence.yaml)。 |
| [AbcInequalityFields.lean][tar] 17–21、45–47、57–87 行 | `Statement` は数体上の `x≠0,1` に対し、正規化した対数高さ・対数根基・次数・判別式を使う3種の評価をまとめます。 | [次数に依存する定数を調べる](data/task/alpoge-abc-followup.yaml)。 |
| [AbcInequalityRelative.lean][tar] 14–28、35–70 行 | `Statement` は相対次数 r の拡大 `F/k` の評価と、全次数での2種の傾きの評価をまとめます。`x≠0,1` が条件です。 | 特殊化の前に[基礎体に依存する項を調べる](data/task/alpoge-abc-followup.yaml)。 |

3件とも末尾の `theorem statement` は `sorry` で終わり、証明欄は未充足です（順に49、87、70行）。
Lean ファイル41件のうち、この3件を実行せずに読みました。[証明本体を含む版の確認が次の課題です](data/task/alpoge-abc-followup.yaml)。
配布物の SHA-256 は `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796` です。
[投稿](data/source/x-alpoge-2026-12-07.yaml)と [Yahoo 掲載の ITmedia 記事](data/source/itmedia-alpoge-2026-12-08.yaml)を読めました。
[MLQ](data/source/mlq-alpoge-2026-12-08.yaml) は再取得時に HTTP 403 でした。[H](data/track/ai-formalization.yaml) に12月8日時点の取得範囲も残しています。

### IUT Proof Explorer と LANA

[Explorer 固定版](data/source/hirorylabo-iut-proof-explorer.yaml) `e6f465051011b4cd93c0094abeaf7fa24314cc9c` · [LANA 基準版][lana]

| 原典 | 射程 | 残る確認 |
|---|---|---|
| [`Iut.classicalABC_iff_abc`][iff] · [記録](data/formalization/iut-classical-abc-iff-finiteness.yaml) | [`Iut.ClassicalABC`][class] ↔ [`FormalConjecturesABC.abc`][local]。左は ε に依存する実数 C の存在と `≤` を使い、正値の指定を省いています。右は有限例外形です。 | この[Explorer 内の二定義の同値](data/claim/iut-classical-abc-iff-finiteness.yaml)に IUT の仮定はありません。同値だけで両辺は得られません。[他の定式化との対応を点検する](data/task/abc-integer-correspondence.yaml)。 |
| [`Iut.abc_of_cor312Variant`][solution] · [記録](data/formalization/iut-variant-to-abc.yaml) | `Iut.Cor312VariantHolds → _root_.ABC`。結論は有限集合の定義で、`Iut.ABC` とは別です。 | [前提][premise]はすべての `D : InitialThetaData.{0}` にわたり、**未解決**です。[条件付きの含意](data/claim/iut-variant-to-abc.yaml) · [前提の確認](data/task/abc-integer-correspondence.yaml)。 |
| [P8(c)][p8] 手順1〜3 | ℚₚ の有限拡大上で、[Ism の2つの定義の関係][step1]、[`pⁿ𝓘_K ⊆ N ⊆ 𝓘_K` を満たす加法部分群 N を自身の中へ写すこと][step2]、[体上の ℚₚ 線形性][step3]を扱います。 | [手順4](data/task/iut-p8.yaml)には各因子上の写像が必要です。 |
| [P8(c) 手順4][factor]と[その先の差][gap] | `IsmFactorStatement` は `OpenStable` を満たす誘導自己同型を、`GapIsmStatement` は像の族で差がゼロとなることを求めます。 | ともに未解決の命題の定義です。[別の族](IUT.md)を使う前に[固定座標の先行研究][fixed]を照合します。 |

外部の abc の結果から、[前提](data/claim/iut-cor312-variant.yaml)、`Wall`、`SSIneq`、IUT の妥当性は推論できません。

### 確認の限界

原典を開けたか、出版状況、数学的な主張、形式化、意味の監査はそれぞれ別に扱います。
今回の `proof-claimed` 2件は著者らへの帰属を示し、登録した宣言は `statement-formalized` にとどめました。
Navigator の**自前監査は 0 件**です。論文は1〜3、59〜60ページと対応する TeX を読み、論証全体は未検証です。
確認した発表履歴、論文ディレクトリ、著者ページに訂正・撤回の表示は見当たりませんでした。返信や後続版は網羅していません。
[Explorer の固定版からの変更][delta]は文書のみです。[LANA の main][upstream] は出典記録に記した4ファイルで照合しました。

[fc]: https://github.com/google-deepmind/formal-conjectures/blob/1646ca16afd6cc7a693d3bdc9f066c4d3cc01a89/FormalConjectures/Wikipedia/ABC.lean#L33-L84
[history]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026
[pdf]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/paper.pdf
[thma]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L116-L137
[search]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4996-L5073
[scope]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/383.md#comparator-links
[challenge]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/ClassicalABC.lean#L35-L67
[basic]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Basic.lean#L12-L19
[bound]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean#L46-L57
[obstruction]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/FiniteObstruction.lean#L16-L17
[finite]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean#L63-L87
[quality]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean#L93-L107
[effective]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/EffectiveABC.lean#L18-L103
[higher]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/SharpHigherABC.lean#L50-L63
[four]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/MinimalFourTermException.lean#L325-L379
[drew]: https://math.mit.edu/~drew/
[mit]: https://math.mit.edu/~drew/abc/
[targets]: https://math.mit.edu/~drew/abc/logs/ClassicalABC.targets.txt
[timeline]: https://math.mit.edu/~drew/abc/logs/timeline.txt
[replay]: https://math.mit.edu/~drew/abc/logs/replay-results.txt
[l4l]: https://math.mit.edu/~drew/abc/logs/l4l-results.txt
[cannot]: https://math.mit.edu/~drew/abc/logs/ClassicalABC.lean4lean.log
[axioms]: https://math.mit.edu/~drew/abc/logs/axioms.log
[hashes]: https://math.mit.edu/~drew/abc/logs/challenge-files.sha256
[terms]: https://math.mit.edu/~drew/abc/logs/comparator-mismatch.txt
[leche]: https://math.mit.edu/~drew/abc/logs/MinimalFourTermException.con-leche-compare.log
[ron]: https://math.mit.edu/~drew/abc/logs/MinimalFourTermException.con-ron-compare.log
[class-log]: https://math.mit.edu/~drew/abc/logs/ClassicalABC.judge.log
[class-stand]: https://math.mit.edu/~drew/abc/logs/ClassicalABC.comparator-v4.34.0.log
[eff-log]: https://math.mit.edu/~drew/abc/logs/EffectiveABC.judge.log
[eff-stand]: https://math.mit.edu/~drew/abc/logs/EffectiveABC.comparator-v4.34.0.log
[high-log]: https://math.mit.edu/~drew/abc/logs/SharpHigherABC.judge.log
[high-stand]: https://math.mit.edu/~drew/abc/logs/SharpHigherABC.comparator-v4.34.0.log
[four-log]: https://math.mit.edu/~drew/abc/logs/MinimalFourTermException.judge.log
[four-stand]: https://math.mit.edu/~drew/abc/logs/MinimalFourTermException.comparator-v4.34.0.log
[x]: https://x.com/__alpoge__/status/2130080183470411888
[tar]: https://alpo.ge/statements_only.tar.gz
[lana]: https://github.com/lana-agents/iut/blob/b4a9966ffe09b5019b57e05b2497972b22799e4a/Iut/Abc/FormalConjectures.lean#L164-L217
[class]: https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/Abc/Classical.lean#L38-L40
[local]: https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/Abc/FormalConjectures.lean#L56-L71
[coprime]: https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/Abc/FormalConjectures.lean#L94-L118
[iff]: https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/Abc/FormalConjectures.lean#L164-L217
[solution]: https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Comparator/Solution.lean#L34-L50
[premise]: https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/Concrete/ThetaRegion.lean#L372-L376
[p8]: https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/OPEN_PROBLEMS.md#p8
[step1]: https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/WallEquiv/IsmLog.lean#L108-L110
[step2]: https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/WallEquiv/IsmLog.lean#L207-L212
[step3]: https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/WallEquiv/IsmLinear.lean#L223-L228
[factor]: https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/WallEquiv/IsmStatements.lean#L106-L126
[gap]: https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/WallEquiv/IsmStatements.lean#L167-L178
[fixed]: https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/prior-art/reviews.md#p8-fixed-ism
[delta]: https://github.com/hirorylabo/iut-proof-explorer/compare/e6f465051011b4cd93c0094abeaf7fa24314cc9c...c3a087a137b9af719608b4cd48e5643085a8b272
[upstream]: https://github.com/lana-agents/iut/compare/b4a9966ffe09b5019b57e05b2497972b22799e4a...ad998c8cdf455058129a390f616bfb3db3854b63
