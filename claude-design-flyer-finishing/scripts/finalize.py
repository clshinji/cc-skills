#!/usr/bin/env python3
"""Claude Design Flyer Finishing — finalize.py.

Claude Design からエクスポートしたスタンドアロン HTML を:
1. 文字組を微調整
2. すべての <img> に意味のある alt を補完
3. 印刷用 CSS (A4 縦、余白 10mm) を追記
4. Headless Chrome で PDF として書き出し

CLI usage:
    python finalize.py path/to/design.html
    # → path/to/design.finalized.html と path/to/design.pdf を出力
"""

from __future__ import annotations

import argparse
from pathlib import Path

from bs4 import BeautifulSoup

DEFAULT_BODY_CSS = """
body {
  font-family: 'Yu Gothic UI', 'Noto Sans JP', sans-serif;
  line-height: 1.7;
  letter-spacing: 0.02em;
}
h1, h2, h3 {
  letter-spacing: 0.04em;
}
""".strip()

DEFAULT_PRINT_CSS = """
@page {
  size: A4 portrait;
  margin: 10mm;
}
@media print {
  body {
    font-family: 'Yu Gothic UI', 'Noto Sans JP', sans-serif;
    line-height: 1.7;
    letter-spacing: 0.02em;
    color: #1F1A17;
  }
  h1, h2, h3 {
    page-break-after: avoid;
    letter-spacing: 0.04em;
  }
  img {
    max-width: 100%;
    height: auto;
    page-break-inside: avoid;
  }
  a {
    color: inherit;
    text-decoration: underline;
  }
}
""".strip()

GENERIC_ALT_TOKENS = {"", "image", "photo", "img", "picture", "figure"}


def ensure_head(soup: BeautifulSoup) -> None:
    """<head> が無ければ作る."""
    if soup.head is not None:
        return
    if soup.html is None:
        html = soup.new_tag("html")
        soup.append(html)
    head = soup.new_tag("head")
    soup.html.insert(0, head)


def adjust_typography(soup: BeautifulSoup) -> None:
    """body のデフォルト文字組を <head> に注入する."""
    ensure_head(soup)
    style = soup.new_tag("style")
    style.string = DEFAULT_BODY_CSS
    soup.head.append(style)


def fill_alt(soup: BeautifulSoup) -> int:
    """alt が空 / 汎用文言の <img> に推測 alt を補完する.

    Returns:
        補完した <img> の数.
    """
    filled = 0
    for img in soup.find_all("img"):
        alt_raw = (img.get("alt") or "").strip()
        if alt_raw.lower() in GENERIC_ALT_TOKENS:
            src = img.get("src", "")
            stem = Path(src).stem if src else ""
            inferred = stem.replace("-", " ").replace("_", " ").strip() or "図"
            img["alt"] = f"{inferred} の説明 (要確認)"
            filled += 1
    return filled


def append_print_css(soup: BeautifulSoup) -> None:
    """印刷用 CSS を <head> に追加する."""
    ensure_head(soup)
    style = soup.new_tag("style", media="print")
    style.string = DEFAULT_PRINT_CSS
    soup.head.append(style)


def render_pdf(html_path: Path, pdf_path: Path) -> None:
    """playwright で HTML を PDF にレンダリングする."""
    from playwright.sync_api import sync_playwright

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page()
        page.goto(f"file://{html_path.resolve()}")
        page.pdf(
            path=str(pdf_path),
            format="A4",
            margin={
                "top": "10mm",
                "right": "10mm",
                "bottom": "10mm",
                "left": "10mm",
            },
            print_background=True,
        )
        browser.close()


def finalize(
    input_path: Path,
    output_html: Path | None = None,
    output_pdf: Path | None = None,
) -> tuple[Path, Path, int]:
    """HTML を仕上げて (finalized.html, pdf, alt_filled_count) を返す."""
    if output_html is None:
        output_html = input_path.with_suffix(".finalized.html")
    if output_pdf is None:
        output_pdf = input_path.with_suffix(".pdf")

    with input_path.open(encoding="utf-8") as f:
        soup = BeautifulSoup(f, "html.parser")

    adjust_typography(soup)
    alt_filled = fill_alt(soup)
    append_print_css(soup)

    output_html.write_text(str(soup), encoding="utf-8")
    render_pdf(output_html, output_pdf)
    return output_html, output_pdf, alt_filled


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Claude Design HTML を仕上げる",
    )
    parser.add_argument("input", type=Path, help="入力 HTML ファイル")
    parser.add_argument("--output-html", type=Path, default=None)
    parser.add_argument("--output-pdf", type=Path, default=None)
    args = parser.parse_args()

    if not args.input.exists():
        print(f"error: input not found: {args.input}")
        return 1

    html_out, pdf_out, alt_filled = finalize(
        args.input,
        output_html=args.output_html,
        output_pdf=args.output_pdf,
    )
    print(f"finalized HTML: {html_out}")
    print(f"PDF: {pdf_out}")
    print(f"alt 補完: {alt_filled} 件 (`(要確認)` 接尾、人間レビュー必須)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
