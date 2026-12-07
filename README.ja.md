# ABC Proof Navigator（日本語）

> **One conjecture. Many paths.**

ABC 予想へのアプローチを、人間と AI エージェントのために見渡す研究地図です。命題、出典、
形式化、監査、未解決の課題、失敗した試行を、それぞれ根拠とともに記録します。

**Private・プレアルファ。** [IUT の索引](data/track/iut.yaml)から、比較器の条件付き含意、
局所不定性の結果、8 件の未解決課題について固定コミットの宣言と出典をたどれます。
ほかの 7 トラックは雛形です。正式 Fork の作成は公開判断まで保留のため、Phase 2 は部分完了です。
[継承した研究資産](INVENTORY.md#7-phase-2-inheritance) · [ロードマップ](ROADMAP.md) ·
[引き継ぎ](HANDOFF.md) · [English](README.md)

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

レコードの追加方法とルールは [AGENTS.md](AGENTS.md) と [RESEARCH_POLICY.md](RESEARCH_POLICY.md)
（英語）にあります。全体の計画は [マスタープラン](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md)、
計画より優先するプロジェクトのルールは [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md) の第 3 節です。

## ライセンス

未定です。Private のうちは定めず、公開の前に決めます（[INVENTORY.md](INVENTORY.md) 第 6 節）。
第三者の成果はリンクで参照し、複製しません。
