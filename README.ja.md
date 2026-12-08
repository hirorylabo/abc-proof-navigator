# ABC Proof Navigator（日本語）

> **One conjecture. Many paths.**

ABC 予想へのアプローチを、人間と AI エージェントのために見渡す研究地図です。命題、出典、
形式化、監査、未解決の課題、失敗した試行を、それぞれ根拠とともに記録します。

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
