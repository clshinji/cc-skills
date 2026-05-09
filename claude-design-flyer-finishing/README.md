# claude-design-flyer-finishing

Claude Design からエクスポートしたスタンドアロン HTML を、note 公開・印刷向けに 1 コマンドで仕上げる Claude Code Skill。

詳細仕様は [`SKILL.md`](./SKILL.md) を参照してください。

## 早見表

| 項目 | 値 |
|---|---|
| 入力 | Claude Design の Standalone HTML 1 ファイル |
| 出力 | `<input>.finalized.html` + `<input>.pdf` |
| 処理 | 文字組調整 / alt 補完 / 印刷 CSS / PDF 化 |
| 依存 | Python 3.10+、`playwright`、`beautifulsoup4` |
| 想定所要時間 | 1 ファイルあたり 5-10 秒 (Headless Chrome 起動時間を含む) |

## クイックスタート

```bash
# 依存をインストール
pip install -r requirements.txt
playwright install chromium

# skill として配置 (Claude Code で自然言語起動したい場合)
mkdir -p ~/.claude/skills
cp -r . ~/.claude/skills/claude-design-flyer-finishing/

# CLI で動作確認
python scripts/finalize.py path/to/your-design.html
```

## テスト

`scripts/finalize.py` の主要関数 (`adjust_typography` / `fill_alt` / `append_print_css`) は副作用が `BeautifulSoup` オブジェクトに閉じているため、ユニットテストを書きやすい構造になっています。

`pytest` で別途 `tests/` 配下にテストを追加してください (このリポジトリでは MVP のため未配置)。

## 関連記事

- [Claude Designを30分触って、AIへの焦りが消えた理由](https://note.com/cc_works_cl) (公開後に実 URL 反映)

## ライセンス

リポジトリルートの [MIT LICENSE](../LICENSE) に従います。
