---
name: claude-design-flyer-finishing
description: Claude Design からエクスポートしたスタンドアロン HTML を仕上げる skill。文字組調整 / alt 補完 / 印刷用 CSS 追加 / PDF 化を一括で実行。30 分でチラシを 1 枚作るワークフローの 3 段目に対応。
allowed-tools: Read, Write, Edit, Bash
---

# Claude Design Flyer Finishing

[Claude Design (Anthropic Labs)](https://www.anthropic.com/news/claude-design-anthropic-labs) からエクスポートしたスタンドアロン HTML を、note 公開や印刷に堪える形に仕上げる Claude Code Skill。

## 起動

Claude Code にこの skill が登録されている状態で、自然言語で起動します:

> このフォルダの design.html を仕上げて PDF にしてください

skill が以下を 1 コマンドで実行します。

1. **文字組を読みやすく微調整**: `font-family` (Yu Gothic UI / Noto Sans JP) / `line-height: 1.7` / `letter-spacing: 0.02em` / 見出しの `letter-spacing: 0.04em` を body にデフォルト適用
2. **alt 属性を補完**: 空・欠落・「image」「photo」などの汎用文言を検出し、ファイル名から推測した暫定 alt に書き換え (公開時は人間が最終確認する前提)
3. **印刷用 CSS を追記**: `@page A4 portrait` / 余白 10mm / `page-break-after: avoid` (見出し直後の改ページ抑制) / `page-break-inside: avoid` (画像分断抑制) を `<head>` に注入
4. **Headless Chrome で PDF を書き出し**: `<input>.pdf` として出力 (A4 縦、印刷背景込み)

## 入力前提

- Claude Design の `Export → Standalone HTML` で得られた HTML 1 ファイル
- 画像は HTML 内に埋め込み (data URI) または相対パスで配置済みであること

## 出力

- `<input>.finalized.html` — alt 補完 + 文字組調整 + print CSS 反映後の HTML
- `<input>.pdf` — 印刷用 PDF (A4 縦、余白 10mm)

## 依存

- Python 3.10 以上
- `playwright` (Headless Chrome ラッパー)
- `beautifulsoup4` (HTML パース)

```bash
pip install -r requirements.txt
playwright install chromium
```

`playwright install chromium` は初回のみ必要です。

## 使い方

### Claude Code skill 経由 (推奨)

`~/.claude/skills/` 配下にこのディレクトリを配置するだけで自然言語起動できます。

```bash
git clone https://github.com/clshinji/cc-skills.git
cp -r cc-skills/claude-design-flyer-finishing ~/.claude/skills/
```

その後 Claude Code で:

> ~/Downloads/design.html を仕上げて

### CLI 直叩き

```bash
python scripts/finalize.py path/to/design.html
# → path/to/design.finalized.html と path/to/design.pdf を出力
```

オプション:

- `--output-html PATH` (デフォルト: `<input>.finalized.html`)
- `--output-pdf PATH` (デフォルト: `<input>.pdf`)

## 制約

- alt 補完は「ファイル名からの推測 + `(要確認)` 接尾」で書き換えるだけです。本格的な意味的 alt が欲しければ Claude API / Vision 経由の追加 step を別途回してください
- 印刷用 CSS は A4 縦・余白 10mm をデフォルトとしています。A4 横や B5 など別サイズが必要な場合は `templates/print.css` を編集するか、`finalize.py` の `DEFAULT_PRINT_CSS` を上書きしてください
- Headless Chrome の PDF レンダリングは Chromium ベースです。CMYK 厳密な印刷物 (オフセット入稿) には別工程の校正が必要です

## 関連記事

[Claude Designを30分触って、AIへの焦りが消えた理由](https://note.com/cc_works_cl) (公開後に実 URL 反映) の **工程 3** を skill 化したもの。記事の文脈で「30 分でチラシを 1 枚仕上げる」全体像を読んでから、この skill を入れると効果が読めます。
