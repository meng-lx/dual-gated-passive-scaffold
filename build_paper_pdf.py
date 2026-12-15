#!/usr/bin/env python
"""Build a styled HTML/PDF draft from the Markdown preprint.

This is a presentation helper only.  It does not change the scientific
content of Paper_draft_v0.1.md.
"""
from __future__ import annotations

import html
import re
import subprocess
import sys
from pathlib import Path

import markdown


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "Paper_draft_v0.1.md"
HTML_OUT = ROOT / "Paper_draft_v0.1.html"
PDF_OUT = ROOT / "Paper_draft_v0.1.pdf"
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")

CSS = """
@page { size: A4; margin: 18mm 17mm 18mm 17mm; }
* { box-sizing: border-box; }
body {
  font-family: Georgia, "Times New Roman", serif;
  font-size: 10.4pt;
  line-height: 1.55;
  color: #111;
  max-width: 780px;
  margin: 0 auto;
  padding: 26px 10px 60px;
}
h1 { font-size: 19pt; line-height: 1.25; margin: 0 0 0.8em; }
h2 { font-size: 13.5pt; margin: 1.8em 0 0.55em; border-bottom: 1px solid #ccc; padding-bottom: 0.18em; }
h3 { font-size: 11.5pt; margin: 1.35em 0 0.4em; }
h1, h2, h3 { page-break-after: avoid; }
p { margin: 0.55em 0; text-align: justify; }
blockquote {
  margin: 0.8em 0 1.2em;
  padding: 0.35em 0.8em;
  border-left: 3px solid #999;
  color: #333;
  font-size: 9.6pt;
  background: #f7f7f7;
}
figure { margin: 1.15em 0 1.35em; page-break-inside: avoid; text-align: center; }
figure img { max-width: 100%; height: auto; }
figcaption { font-size: 9pt; line-height: 1.4; color: #222; text-align: left; margin-top: 0.5em; }
table { border-collapse: collapse; width: 100%; margin: 0.9em 0; font-size: 9.2pt; page-break-inside: avoid; }
th, td { border-bottom: 1px solid #ddd; padding: 0.25em 0.4em; vertical-align: top; }
th { background: #f3f3f3; font-weight: 600; }
code { font-family: Consolas, "Courier New", monospace; font-size: 0.9em; background: #f3f3f3; padding: 0.08em 0.25em; }
pre { font-size: 8.8pt; background: #f6f6f6; padding: 0.7em; overflow-x: auto; }
a { color: #1a4f8a; text-decoration: none; }
.math.inline { white-space: nowrap; }
.math.block { margin: 0.85em 0; text-align: center; overflow-x: auto; }
hr { border: 0; border-top: 1px solid #ddd; margin: 1.4em 0; }
@media print {
  body { max-width: none; margin: 0; padding: 0; }
  h2 { page-break-before: auto; }
  figure, table { page-break-inside: avoid; }
}
"""


def protect_math(text: str) -> tuple[str, list[tuple[str, bool]]]:
    """Replace math with tokens so Markdown cannot alter LaTeX."""
    maths: list[tuple[str, bool]] = []

    def display(m: re.Match[str]) -> str:
        maths.append((m.group(1).strip(), True))
        return f"@@MATH{len(maths) - 1:04d}@@"

    def inline(m: re.Match[str]) -> str:
        maths.append((m.group(1).strip(), False))
        return f"@@MATH{len(maths) - 1:04d}@@"

    text = re.sub(r"\$\$(.+?)\$\$", display, text, flags=re.S)
    text = re.sub(r"(?<!\$)\$(?!\$)([^$\n]+?)\$(?!\$)", inline, text)
    return text, maths


def restore_math(text: str, maths: list[tuple[str, bool]]) -> str:
    """Restore tokens as MathJax delimiters, promoting bare display blocks."""
    for i, (math, is_display) in enumerate(maths):
        token = f"@@MATH{i:04d}@@"
        if is_display:
            replacement = rf'<div class="math block">\[{math}\]</div>'
            text = re.sub(
                rf"<p>\s*{re.escape(token)}\s*</p>",
                lambda _m, value=replacement: value,
                text,
            )
            text = text.replace(token, replacement)
        else:
            text = text.replace(token, rf'<span class="math inline">\({math}\)</span>')
    return text


def figures_from_images(text: str) -> str:
    """Turn a Markdown image paragraph into a figure with a caption."""

    def repl(m: re.Match[str]) -> str:
        alt = html.unescape(m.group(1))
        src = html.unescape(m.group(2))
        alt = alt.split("</br>")[0]
        alt = alt.split("Source file:")[0].rstrip()
        alt = alt.replace("`", "")
        return (
            f'<figure><img src="{src}" alt="Figure" />'
            f"<figcaption>{alt}</figcaption></figure>"
        )

    return re.sub(
        r'<p><img alt="([^"]*)" src="([^"]*)"\s*/?></p>',
        repl,
        text,
    )


def main() -> int:
    source = SOURCE.read_text(encoding="utf-8")
    protected, maths = protect_math(source)
    body = markdown.markdown(
        protected,
        extensions=["tables", "fenced_code", "sane_lists"],
    )
    body = figures_from_images(body)
    body = restore_math(body, maths)

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>High-tolerance dual-gated passive scaffolds</title>
<style>{CSS}</style>
<script>
window.MathJax = {{
  tex: {{
    inlineMath: [['\\\\(', '\\\\)']],
    displayMath: [['\\\\[', '\\\\]']],
    tags: 'ams'
  }},
  options: {{
    skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code']
  }}
}};
</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"></script>
</head>
<body>
{body}
</body>
</html>
"""
    HTML_OUT.write_text(doc, encoding="utf-8")
    print(f"Wrote {HTML_OUT}")

    if "--pdf" in sys.argv:
        if not EDGE.exists():
            print(f"Edge not found: {EDGE}", file=sys.stderr)
            return 2
        cmd = [
            str(EDGE),
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            "--print-to-pdf=" + str(PDF_OUT),
            "--virtual-time-budget=20000",
            HTML_OUT.as_uri(),
        ]
        proc = subprocess.run(cmd, check=False)
        print(f"Edge exit code: {proc.returncode}")
        if proc.returncode == 0 and PDF_OUT.exists():
            print(f"Wrote {PDF_OUT}")
            return 0
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
