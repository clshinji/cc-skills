# cc-skills

Claude Code 用の skill 集。個人事業主・副業層が note 記事から続けて使える「再利用可能な小さい仕事道具」を集めます。

## 収録 skill

| Skill | 用途 | 関連 note 記事 |
|---|---|---|
| [`claude-design-flyer-finishing`](./claude-design-flyer-finishing/) | Claude Design からエクスポートしたスタンドアロン HTML を仕上げる (文字組調整 / alt 補完 / 印刷 CSS / PDF 化) | [Claude Designを30分触って、AIへの焦りが消えた理由](https://note.com/cc_works_cl) (公開後に実 URL 反映) |

## インストール

各 skill のディレクトリ配下に `SKILL.md` と必要なスクリプトが揃っています。Claude Code に skill を登録する場合:

```bash
git clone https://github.com/clshinji/cc-skills.git
cp -r cc-skills/<skill-name> ~/.claude/skills/
```

必要な skill だけ取得したい場合は sparse checkout が便利です:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/clshinji/cc-skills.git
cd cc-skills
git sparse-checkout set claude-design-flyer-finishing
```

## 設計方針

- **note 記事と 1:1 対応**: 各 skill は note 記事の「実装の出口」として機能する。記事の中で具体例を読み、skill を入れて自分の手元で再現する、というハンドオフ
- **対象は個人事業主・副業層**: 大規模インフラや高度な設定を要さない、`pip install` と `~/.claude/skills/` への配置で動くサイズ
- **試して語る**: 著者が実際に通したワークフローのみを skill 化する (機能カタログ的な羅列はしない)

## ライセンス

[MIT](./LICENSE)

## 著者

- GitHub: [@clshinji](https://github.com/clshinji)
- note: [CWorksL](https://note.com/cc_works_cl)
