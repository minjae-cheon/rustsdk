"""Render the verified Markdown chapters as standalone HTML and EPUB."""

import subprocess
import sys
from html import escape
from pathlib import Path

import check

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
TITLE = "Rust 기초 — C++20 및 Go와 비교"


def pandoc(source, *args):
    return subprocess.run(
        ["pandoc", "-f", "markdown-smart", "--wrap=none", *args],
        input=source, text=True, stdout=subprocess.PIPE, check=True
    ).stdout


def build(out):
    chapters, toc = [], []
    for n in range(1, 13):
        path = ROOT / "lessons" / f"{n:02}.md"
        content = path.read_text(encoding="utf-8").split("\n---\n")[0]
        title, body = content.split("\n", 1)
        toc.append(f'<a href="#c{n}">{escape(title[2:])}</a>')
        body = body.replace("```rust,compile_fail", "```rust")
        chapters.append(f"{title} {{#c{n}}}\n{body.strip()}\n")
    source = "\n".join(chapters)
    pandoc(source, "-t", "epub3", "-o", str(out / "rust-basics.epub"),
           "--toc", "--toc-depth=1", "--epub-title-page=false",
           "--no-highlight", "--css", str(TOOLS / "epub.css"),
           "-M", "lang=ko", "-M", f"title={TITLE}", "-M", "toc-title=목차")
    html = pandoc(source, "-t", "html5", "--section-divs")
    css = (TOOLS / "reader.css").read_text(encoding="utf-8")
    page = f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title><style>{css}</style></head>
<body>
<header><a href="#contents">Rust 기초</a><a href="#contents">목차 ↑</a></header>
<main>
<nav id="contents" aria-label="목차">
<h2>C++20 및 Go와 비교</h2>{''.join(toc)}
</nav>
{html}
<footer><a href="#contents">목차로 돌아가기 ↑</a></footer>
</main></body></html>"""
    (out / "rust-basics.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    check.main()
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist"
    out.mkdir(exist_ok=True, parents=True)
    build(out)
