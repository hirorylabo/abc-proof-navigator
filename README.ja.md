# ABC Proof Navigator

[English](README.md) · [研究データ](data/) · [未解決の課題](data/task/) · [AI と参加する](#contribute) · [更新履歴](RELEASE_NOTES.md)

**ABC 予想に関する主張には、どんな仮定が必要でしょうか。** この研究地図では、命題から出典、Lean での記述、残された課題、過去の試行までたどれます。

まず、ABC 予想を[定数を使って述べる形](data/claim/abc-conjecture.yaml)と[例外が有限個だと述べる形](data/claim/abc-finiteness.yaml)を読み比べてください。IUT 分野で収録した[条件付きの含意](data/dependency/iut-variant-implies-abc-finiteness.yaml)は、系3.12の変種を仮定して、後者を導くものです。仮定は未解決です。IUT 全体の検証や ABC 予想の解決を報告するものではありません。

## 8分野をたどる

**2026年12月12日のベータ版更新分**では7分野に研究記録があり、B は概要のみです。H は複数の分野にまたがる形式化・検証の手段を扱います。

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

命題32件、出典94件、依存関係6件、形式化19件、未解決の課題13件、過去の試行5件を収録しました。出典のうち77件は Navigator での原典確認が済んでいません。取り込み元が行った調査と、Navigator での確認を区別しています。

形式化の状態はすべて `statement-formalized` です。定理と、目標を定義した段階の命題の両方を含みます。Navigator 独自の監査記録は0件です。[研究方針](RESEARCH_POLICY.md)で、状態ごとに必要な根拠を説明しています。LANA や収録対象の研究者から独立したプロジェクトです。

## 手元で検査する

[YAML データ](data/)と[スキーマ](schemas/)は、Lean をインストールせずに検査できます。ソースのディレクトリに移動し、Python 3.13 とシェルで次のコマンドを実行します。

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
./scripts/check.sh
```

データ、根拠の記載ルール、内部リンク、テストを検査します。外部の出典の内容は別に確認する必要があります。IUT の配布版との照合方法は[連携ガイド](IUT.md#compare-two-checkouts)にあります。Navigator は Git の SHA-256 形式を使っています。Git 2.30 以降で取得するか、配布アーカイブを展開してください。

[参加方法](CONTRIBUTING.md) · [エージェント向け手順](AGENTS.md) · [ロードマップ](ROADMAP.md) · [引き継ぎ](HANDOFF.md)

<a id="contribute"></a>

## 手元の AI エージェントで参加する

[data/task/](data/task/) の未着手の課題は、1 回のセッションで扱える大きさにしてあります。各課題には、
対象、完了の条件（`done_when`）、確かめ方（`verify`）が書いてあります。検査は Python だけで数秒で
終わるので、どのエージェント、ハーネス、モデルでも参加できます。特定のモデルや有料サービスは
前提にしていません。

1. `state` が `open` の課題を選び、[data/attempt/](data/attempt/) にある過去の試行を読んで、
   同じ行き止まりを繰り返さないようにします。
2. 課題 id を書いた draft PR か Issue で予約します。進捗がないまま 72 時間たつと予約は失効します。
3. エージェントには [README.md の定型プロンプト](README.md#contribute-with-your-own-ai-agent)（英語）を
   渡すか、自分で [AGENTS.md](AGENTS.md) に従います。
4. `./scripts/check.sh` を通し、確かめたことと確かめていないことを書いて `main` へ PR を出します。
   理由つきの失敗した試行も貢献です。

受け付ける貢献と受け付けないものは [CONTRIBUTING.md](CONTRIBUTING.md)（英語）にあります。IUT
そのものの Lean の作業は IUT の研究リポジトリ（[関連リポジトリ](#関連リポジトリ)）で受け付けていて、
そちらにも予約の手順があります。

## 関連リポジトリ

[IUT Proof Explorer 日本語ガイド](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/docs/ja.md)では、2つの定理の仮定と Lean で確認する手順を紹介しています。[IUT 分野の読み方](IUT.md)から元の宣言に移動できます。

## ライセンス

| 部分 | ライセンス |
|---|---|
| コード（`scripts/`、`schemas/`、`tests/`、`requirements.txt` など） | [Apache-2.0](LICENSE) |
| データ（`data/`）と文書（`*.md`） | [CC BY 4.0](LICENSE-DATA) |

原論文と外部の Lean コードは各出典のライセンスに従います。[出典と帰属](NOTICE)を確認してください。引用は [CITATION.cff](CITATION.cff) を参照してください。
