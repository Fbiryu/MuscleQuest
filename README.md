# MuscleQuest

簡易的な筋トレ記録SNSアプリのプロトタイプです。

## セットアップ

```bash
pip install -r requirements.txt
python app.py
```

ブラウザで http://localhost:5000 を開いて利用します。

## Netlifyでのテストデプロイ

静的ファイルを生成してNetlifyにデプロイできます。

```bash
pip install -r requirements.txt
python build.py             # build/ ディレクトリに静的サイトを生成
netlify deploy --dir=build  # Netlify CLIでテストデプロイ
```
