# ABC Proof Navigator（日本語）

> **One conjecture. Many paths.**

ABC 予想へのアプローチを、人間と AI エージェントのために見渡す研究地図です。命題、出典、
形式化、監査、未解決の課題、失敗した試行を、それぞれ根拠とともに記録します。
手元の AI エージェントで、余った利用枠とその時いちばん強いモデルを使って、気軽に貢献できるように
工夫しています。課題を 1 つ選び、予約し、検査を通して、PR を出してください（[参加の手順](#contribute)）。
シェルのコマンドを実行できるエージェントなら何でも構いません。採否は、どのモデルが書いたかではなく、
検査と根拠で決めます。この地図は abc 予想の証明ではありません。

**早い段階の公開ベータ（v0.1.0-beta、2026-12-08 公開）。** [IUT の索引](data/track/iut.yaml)では、
比較器の条件付き含意、局所不定性の結果、8 件の未解決課題を、IUT の研究リポジトリ
[`hirorylabo/iut-proof-explorer`](https://github.com/hirorylabo/iut-proof-explorer)（同じ日に公開）の
固定コミットの宣言と出典にたどれます。ほかに 6 トラック（Pasten・志村曲線、超越数論、解析的数論、Vojta、
関数体の類似、AI による形式数学）に、2026-12-08 に出典つきの初期レコードを足しました。Joshi のトラックは
まだ雛形です。Web ポータルはまだありません（YAML レコードと検証スクリプトのみ）。
このベータは、[ロードマップ](ROADMAP.md)の Phase 9（v0.1.0 正式版）とは別のもので、Phase 9 の
完了条件は満たしていません。
[リリースノート](RELEASE_NOTES.md)（英語） · [継承した研究資産](INVENTORY.md#7-phase-2-inheritance) ·
[ロードマップ](ROADMAP.md) · [引き継ぎ](HANDOFF.md) · [English](README.md)

## これは何か

- ABC 研究の全体像を機械可読にした索引です。[data/](data/) に 1 ファイル 1 件の YAML
  レコードがあり、[schemas/](schemas/) の JSON Schema と、[研究ポリシー](RESEARCH_POLICY.md)
  の根拠ルールを機械的に検査する検証スクリプトがあります。文書、Web ポータル、エージェント
  向けの課題一覧は、このレコードから生成する予定です（Phase 5・6）。
- ルートに対して中立です。IUT を含むどのルートについても、正しいとも誤りとも前提にせず、
  主張、論争、失敗、訂正を同じように記録します。
- 独立しています。LANA プロジェクトの公開された形式化の取り組みに着想を得ていますが、LANA
  や記録する研究の著者と提携しておらず、承認も受けていません。

証明でも、研究者の評価でも、他プロジェクトのコードの複製でもありません。外部の成果は
固定した版へのリンクで参照します。

出典レコードは、誰かが原典を開き、確認した人・日付・方法（`retrieval`）を記録するまで
`unverified` のままです。IUT の先行研究一覧から取り込んだもののほぼすべてを含め、多くの出典は
まだ `unverified` で、その一覧の確認記録をそのまま持っています。記録に頼る前に原典を確かめて
ください。

## 使い方

```sh
python3 -m pip install -r requirements.txt
./scripts/check.sh
```

このリポジトリは SHA-256 のオブジェクト ID を使います。GitHub ではまだ public preview の機能で、
clone には Git 2.30 以上が必要です（[GitHub の説明](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories)）。

レコードの追加方法とルールは [AGENTS.md](AGENTS.md) と [RESEARCH_POLICY.md](RESEARCH_POLICY.md)
（英語）にあります。全体の計画は [マスタープラン](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md)、
計画より優先するプロジェクトのルールは [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md) の第 3 節です。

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

- [`hirorylabo/iut-proof-explorer`](https://github.com/hirorylabo/iut-proof-explorer): IUT の
  Lean 研究。GitHub の fork ではない新しい独立のリポジトリとして 2026-12-08 に公開しました。
  ここに記録した研究の固定版は `0677c951eeef9676a2c024e008b3bb264bf5451b` です。

## ライセンス

| 部分 | ライセンス |
|---|---|
| コード（`scripts/`、`schemas/`、`tests/`、`requirements.txt` など） | [Apache-2.0](LICENSE) |
| データ（`data/`）と文書（`*.md`） | [CC BY 4.0](LICENSE-DATA) |

第三者の成果（論文、リポジトリ、Lean コード）は固定した版へのリンクで参照し、複製していません。
それぞれ元のライセンスに従います。引用は [CITATION.cff](CITATION.cff) を参照してください。
