"""Markdown -> A4 PDF for the CAL answers, with LaTeX rendered by KaTeX.

Why this tool exists: the previous tutorial PDFs were produced by headless Chrome (Skia/PDF).
Chrome is not installed here, but Edge is, and Edge's headless print-to-pdf is the same engine.
Markdown is converted with `markdown`, math spans are protected before conversion (otherwise
`_` and `*` inside LaTeX become emphasis), then KaTeX auto-render typesets them client-side and
Edge prints after the JS has run (`--virtual-time-budget`).

Usage:
  python _tools/md2pdf.py "Homework 6/Answers.md" ["Homework 6/Answers.pdf"]
"""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown

EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")

CSS = """
@page { size: A4; margin: 17mm 15mm 16mm 15mm; }
html { -webkit-print-color-adjust: exact; }
body { font-family: "Cambria", "Segoe UI", serif; font-size: 10.5pt; line-height: 1.38; color:#111; }
h1 { font-size: 17pt; margin: 0 0 6pt 0; }
h2 { font-size: 13.5pt; margin: 14pt 0 5pt; border-bottom: 1px solid #bbb; padding-bottom: 2pt; }
h3 { font-size: 11.5pt; margin: 11pt 0 4pt; page-break-after: avoid; }
p, li { margin: 3pt 0; }
ul, ol { margin: 3pt 0 3pt 14pt; padding: 0; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0; font-size: 9.5pt; }
th, td { border: 1px solid #999; padding: 3pt 4pt; text-align: left; vertical-align: top; }
th { background: #eee; }
pre { background: #f6f6f6; border: 1px solid #ddd; padding: 5pt; white-space: pre-wrap; font-size: 9pt; }
code { font-family: "Cascadia Mono", Consolas, monospace; font-size: 9pt; }
blockquote { border-left: 3px solid #bbb; margin: 5pt 0; padding-left: 8pt; color: #444; }
hr { border: none; border-top: 1px solid #ccc; margin: 9pt 0; }
.katex-display { margin: 4pt 0; }
"""


def protect_math(md: str) -> tuple[str, list[str]]:
    store: list[str] = []

    def repl(m: re.Match) -> str:
        store.append(m.group(0))
        return f"@@MATH{len(store) - 1}@@"

    # display first, then inline; do not cross blank lines for inline math
    md = re.sub(r"\$\$.*?\$\$", repl, md, flags=re.S)
    md = re.sub(r"(?<!\$)\$[^$\n]+?\$(?!\$)", repl, md)
    return md, store


def restore_math(html: str, store: list[str]) -> str:
    for i, tex in enumerate(store):
        tex = tex.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        html = html.replace(f"@@MATH{i}@@", tex)
    return html


def render(md_path: Path, pdf_path: Path) -> None:
    md = md_path.read_text(encoding="utf-8")
    # KaTeX rejects \emph inside some expressions; \textit is the supported equivalent.
    md = md.replace("\\emph{", "\\textit{")
    md, store = protect_math(md)
    body = markdown.markdown(md, extensions=["tables", "fenced_code", "sane_lists"])
    body = restore_math(body, store)
    html = f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"
 onload="renderMathInElement(document.body, {{delimiters:[
   {{left:'$$',right:'$$',display:true}},
   {{left:'$',right:'$',display:false}},
   {{left:'\\\\(',right:'\\\\)',display:false}},
   {{left:'\\\\[',right:'\\\\]',display:true}}]}});"></script>
<style>{CSS}</style></head><body>{body}</body></html>"""
    tmp = Path(tempfile.gettempdir()) / "opencode" / (pdf_path.stem + ".html")
    tmp.parent.mkdir(parents=True, exist_ok=True)
    tmp.write_text(html, encoding="utf-8")

    cmd = [str(EDGE), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
           "--virtual-time-budget=20000", f"--print-to-pdf={pdf_path}", tmp.as_uri()]
    subprocess.run(cmd, check=True, capture_output=True)
    tmp.unlink(missing_ok=True)


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    md_path = Path(sys.argv[1]).resolve()
    pdf_path = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else md_path.with_suffix(".pdf")
    render(md_path, pdf_path)
    print(f"{md_path.name} -> {pdf_path} ({pdf_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
