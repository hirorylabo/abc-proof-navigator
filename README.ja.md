# ABC Proof Navigator

日本語の本文と図は [README の日本語](README.md#日本語) にあります。

[整数 abc の比較表](ABC.md#整数-abc) · [日本語はこちら](README.md#日本語) · [English](README.md)

<a id="contribute"></a>

参加手順、ライセンス、検査コマンドは README の日本語節にまとめています。コード（`scripts/`、`schemas/`、`tests/`、`requirements.txt` など）は [Apache-2.0](LICENSE)、データ（`data/`）と文書（`*.md`）は [CC BY 4.0](LICENSE-DATA) です。

ソースのディレクトリで、Python 3.13 とシェルから次を実行します。

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
./scripts/check.sh
```
