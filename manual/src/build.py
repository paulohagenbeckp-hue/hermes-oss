#!/usr/bin/env python3
"""Monta os três PDFs do manual Todo Mundo Vende v3.0 (Casa da Cópia).

Um único conteúdo (body-1/2/3.html) + três temas CSS = três PDFs.
Renderização via Chromium headless (mesmo pipeline da v2.0)."""
import os, subprocess, sys

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
OUT = os.path.join(ROOT, "dist")
FONTS = os.path.join(ROOT, "fonts")
CHROME = "/opt/pw-browsers/chromium-1194/chrome-linux/chrome"

THEMES = {
    "1-RETICULA": "theme-1-reticula.css",
    "2-CARTAZ": "theme-2-cartaz.css",
    "3-TINTA": "theme-3-tinta.css",
    "DEFINITIVO": "theme-final.css",
}

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

def main():
    os.makedirs(OUT, exist_ok=True)
    fonts_css = read(os.path.join(FONTS, "fonts-local.css")).replace("url(", f"url(file://{FONTS}/")
    body = "\n".join(read(os.path.join(SRC, f"body-{i}.html")) for i in (1, 2, 3))
    base = read(os.path.join(SRC, "base.css"))
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for name, theme_file in THEMES.items():
        if only and only not in name:
            continue
        theme = read(os.path.join(SRC, theme_file))
        html = ("<!doctype html><html><head><meta charset='utf-8'>"
                f"<style>{fonts_css}</style><style>{base}</style><style>{theme}</style>"
                f"</head><body>{body}</body></html>")
        html_path = os.path.join(OUT, "definitiva.html" if name == "DEFINITIVO" else f"opcao-{name.lower()}.html")
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html)
        out_name = "TODO_MUNDO_VENDE_v3_DEFINITIVA.pdf" if name == "DEFINITIVO" else f"TodoMundoVende_v3_OPCAO_{name}.pdf"
        pdf_path = os.path.join(OUT, out_name)
        subprocess.run([
            CHROME, "--headless=new", "--no-sandbox", "--disable-gpu",
            f"--print-to-pdf={pdf_path}", "--no-pdf-header-footer",
            f"file://{html_path}",
        ], check=True, capture_output=True)
        print("ok:", pdf_path)

if __name__ == "__main__":
    main()
