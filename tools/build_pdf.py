"""Genera el informe completo como un solo PDF con indice navegable y numeros de pagina.

Antes, cada capitulo se exportaba por separado con la extension Markdown PDF y el indice
del README enlazaba a los archivos .md del equipo que exportaba (file:///C:/Users/...).
Este script:

  1. Une README.md y report/*.md, en orden de lectura, en build/informe.html.
  2. Cambia los enlaces "report/xx.md#ancla" por anclas internas "#ancla" y ajusta las
     rutas de las imagenes.
  3. Convierte el Markdown con markdown-it (el mismo motor que usa Markdown PDF) y aplica
     .vscode/print.css.
  4. Imprime el PDF dos veces con Chromium: la primera para saber en que pagina cae cada
     titulo (cada uno lleva una marca invisible "ZQX<n>XQZ" que se busca en el texto del
     PDF; solo letras y numeros, porque algunas fuentes no exportan bien los simbolos) y
     la segunda para escribir esos numeros en el indice. En la primera tambien mide el
     ancho con que se muestra cada imagen; en la segunda usa copias reducidas (build/img),
     y el PDF baja de unos 84 MB a unos 24 MB sin cambiar la diagramacion.
  5. Revisa que ningun enlace del PDF apunte a file://.

Requisitos:
    pip install markdown-it-py playwright pypdf pillow
    playwright install chromium        (o tener Microsoft Edge o Google Chrome instalado)

Uso:
    python tools/build_pdf.py                    # build/informe.pdf
    python tools/build_pdf.py --out README.pdf
"""

import argparse
import asyncio
import html
import os
import math
import re
from urllib.parse import unquote
import sys
import unicodedata

from markdown_it import MarkdownIt
from pypdf import PdfReader

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
ORDER = ["README.md", "01-student-outcome.md", "02-smart-objetives.md", "11-chapter1-introduction.md",
         "12-chapter2-requirements-development-and-software-solution-design.md",
         "13-chapter3-solution-ui-ux-design.md", "14-chapter4-product-implementation-and-validation.md",
         "27-conclusions.md", "28-glossary.md", "29-bibliography.md", "30-annexes.md"]
# Archivos que se imprimen en hojas A3 horizontales (antes lo pedian con <div class="landscape">).
LANDSCAPE = {"01-student-outcome.md"}

BASE_CSS = """
body { font-family: "Segoe UI", "Noto Sans", Arial, sans-serif; font-size: 14px; line-height: 1.55; color: #1f2328; }
h1, h2, h3, h4, h5, h6 { line-height: 1.25; margin: 1.2em 0 0.6em; }
h1 { font-size: 1.9em; } h2 { font-size: 1.5em; } h3 { font-size: 1.25em; } h4 { font-size: 1.1em; }
table { border-collapse: collapse; margin: 8px 0 14px; }
th, td { border: 1px solid #d0d7de; padding: 5px 9px; vertical-align: top; }
th { background: #f6f8fa; }
code { font-family: Consolas, "Cascadia Mono", monospace; font-size: 0.9em; }
pre { padding: 10px 12px; overflow-wrap: anywhere; white-space: pre-wrap; }
blockquote { margin: 0 0 0 12px; padding-left: 12px; border-left: 4px solid #d0d7de; color: #57606a; }
"""
BUILD_CSS = """
/* La regla body:has(.landscape) de print.css volveria horizontal todo el PDF unico. */
body:has(.landscape) { page: auto; }
.landscape { display: none; }
@page { size: A4; }
@page horizontal { size: A3 landscape; }
section.pagina-horizontal { page: horizontal; }
section.pagina-horizontal table { width: 100%; font-size: 12px; line-height: 1.4; }
section.pagina-horizontal td:first-child { width: 14%; }
section.pagina-horizontal td:nth-child(2) { width: 52%; }
section.documento { break-before: page; }
section.documento:first-of-type { break-before: auto; }
.toc a { display: flex; align-items: baseline; color: #1f2328 !important; text-decoration: none; }
.toc a .toc-text { flex: 0 1 auto; }
.toc a .toc-fill { flex: 1 1 auto; border-bottom: 1px dotted #8c959f; margin: 0 6px; min-width: 12px; }
.toc a .toc-page { flex: 0 0 auto; font-variant-numeric: tabular-nums; }
.pdf-marker { font-size: 1px; color: #fff; }
.pdf-marker.oculta { visibility: hidden; }
"""


def slug(text):
    """Ancla al estilo de GitHub, la misma que usa el indice del README."""
    text = html.unescape(re.sub(r"<[^>]+>", "", text)).strip().lower()
    text = "".join(c for c in text if c.isalnum() or c in " -_" or unicodedata.category(c).startswith("L"))
    return text.replace(" ", "-")


def doc_id(name):
    return "doc-" + os.path.splitext(name)[0]


def rewrite_links(text, name):
    # Un enlace vacio, como "[Enlace del video TB2]()", queda como texto: en el PDF apuntaria al archivo local.
    text = re.sub(r"(?<!!)\[([^\]]+)\]\(\)", r"\1", text)
    # report/xx.md#ancla, xx.md#ancla y ../report/xx.md -> anclas internas
    text = re.sub(r"\]\((?:\.\./)?(?:report/)?([\w.-]+)\.md#([^)]+)\)", lambda m: f"](#{m.group(2)})", text)
    text = re.sub(r"\]\((?:\.\./)?(?:report/)?([\w.-]+)\.md\)", lambda m: f"](#{doc_id(m.group(1) + '.md')})", text)
    if name == "README.md":  # el HTML vive en build/, al lado de assets/
        text = re.sub(r'(\]\(|src=")(?:\./)?assets/', r"\1../assets/", text)
    return text


def convert(markers):
    md = MarkdownIt("commonmark", {"html": True, "linkify": False, "typographer": False}).enable(["table", "strikethrough"])
    parts, seen, headings = [], {}, []
    for name in ORDER:
        path = os.path.join(ROOT, name) if name == "README.md" else os.path.join(ROOT, "report", name)
        text = rewrite_links(open(path, encoding="utf-8").read(), name)
        body = md.render(text)

        def add_id(m):
            level, attrs, inner = m.group(1), m.group(2), m.group(3)
            base = slug(inner)
            count = seen.get(base, 0)
            seen[base] = count + 1
            anchor = base if count == 0 else f"{base}-{count}"
            headings.append(anchor)
            # La marca ocupa el mismo espacio en las dos pasadas; en la final queda oculta y no se imprime.
            hidden = "" if markers else " oculta"
            marker = f'<span class="pdf-marker{hidden}">ZQX{len(headings) - 1}XQZ</span>'
            return f'<h{level}{attrs} id="{anchor}">{marker}{inner}</h{level}>'

        body = re.sub(r"<h([1-6])([^>]*)>(.*?)</h\1>", add_id, body, flags=re.S)
        classes = "documento pagina-horizontal" if name in LANDSCAPE else "documento"
        parts.append(f'<section id="{doc_id(name)}" class="{classes}">\n{body}\n</section>')
    return "\n".join(parts), headings


# Resolucion de las imagenes en el PDF, en veces su ancho mostrado (1 px CSS = 1/96 de
# pulgada, asi que 2,5 equivale a unos 240 ppp). Las originales (hasta 8000 px, y capturas
# de 1080 px mostradas a 2 cm) inflaban el PDF a mas de 80 MB.
SCALE = 1.6


def optimize_images(content, shown):
    """Cambia cada imagen de assets/ por una copia en build/img reducida a SCALE veces el ancho
    con que se muestra (medido en la pasada 1). Como la copia sigue siendo mas ancha que su
    espacio, la diagramacion no cambia."""
    from PIL import Image

    def swap(m):
        rel = unquote(m.group(2))
        src = os.path.join(ROOT, rel)
        width_shown = shown.get(m.group(2)) or shown.get(rel)
        if not width_shown or not os.path.isfile(src) or not rel.lower().endswith((".png", ".jpg", ".jpeg")):
            return m.group(0)
        # Se conserva la ruta (img/assets/img/...) porque print.css elige reglas por la ruta.
        # El ancho va en el nombre para no reutilizar una copia hecha para otro tamano.
        base = os.path.join(BUILD, "img", os.path.splitext(rel)[0]) + f"-{math.ceil(width_shown)}"
        done = [base + e for e in (".jpg", ".png")
                if os.path.exists(base + e) and os.path.getmtime(base + e) >= os.path.getmtime(src)]
        if done:
            keep = done[0]
        else:
            os.makedirs(os.path.dirname(base), exist_ok=True)
            image = Image.open(src)
            width, height = image.size
            target = math.ceil(width_shown * SCALE)
            # Solo se reduce si la imagen ya se mostraba achicada; si se muestra a su tamano
            # natural, achicarla la haria verse mas pequena.
            if width_shown < width - 1 and target < width:
                image = image.resize((target, max(1, round(height * target / width))), Image.LANCZOS)
            # La pagina es blanca: las transparencias se aplanan sobre blanco. Se guarda en el
            # formato que pese menos (JPEG para capturas y fotos, PNG para diagramas planos).
            rgba = image.convert("RGBA")
            flat = Image.new("RGB", rgba.size, "white")
            flat.paste(rgba, mask=rgba.split()[3])
            flat.save(base + ".jpg", "JPEG", quality=80, optimize=True)
            flat.save(base + ".png", "PNG", optimize=True)
            small = os.path.getsize(base + ".jpg") <= os.path.getsize(base + ".png")
            keep = base + (".jpg" if small else ".png")
            os.remove(base + (".png" if small else ".jpg"))
        return m.group(1) + os.path.relpath(keep, BUILD).replace(os.sep, "/") + '"'

    return re.sub(r'(<img[^>]*?src=")\.\./(assets/[^"]+)"', swap, content)


def build_toc(content, pages=None):
    """Convierte los enlaces del CONTENIDO del README en lineas con puntos y numero de pagina."""
    start = content.find(">CONTENIDO</h2>")
    if start < 0:
        return content
    end = content.find("page-break-after", start)
    block = content[start:end]

    def line(m):
        target, label = m.group(1), m.group(2)
        page = str(pages.get(unquote(target), "")) if pages is not None else "000"
        return (f'<a href="#{target}"><span class="toc-text">{label}</span>'
                f'<span class="toc-fill"></span><span class="toc-page">{page}</span></a>')

    block = re.sub(r'<a href="#([^"]+)">(.*?)</a>', line, block, flags=re.S)
    return content[:start] + block.replace("<ul>", '<ul class="toc">').replace("<p>", '<p class="toc">') + content[end:]


def page_html(content):
    css = open(os.path.join(ROOT, ".vscode", "print.css"), encoding="utf-8").read()
    return ("<!DOCTYPE html><html lang=\"es\"><head><meta charset=\"utf-8\"><title>Informe Healthify</title>"
            f"<style>{BASE_CSS}</style><style>{css}</style><style>{BUILD_CSS}</style></head>"
            f"<body>{content}</body></html>")


async def print_pdf(html_path, pdf_path, measure=False):
    """Imprime el PDF. Con measure=True devuelve el mayor ancho (px CSS) con que se muestra cada imagen."""
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        browser = None
        for kwargs in ({"channel": "msedge"}, {"channel": "chrome"}, {}):
            try:
                browser = await p.chromium.launch(**kwargs)
                break
            except Exception:
                continue
        if browser is None:
            sys.exit("No se encontro un navegador. Ejecuta: playwright install chromium")
        # 190 mm de ancho util (A4 menos margenes) son unos 718 px CSS.
        page = await browser.new_page(viewport={"width": 718, "height": 1000})
        await page.emulate_media(media="print")
        await page.goto("file:///" + html_path.replace(os.sep, "/"), wait_until="networkidle")
        await page.pdf(path=pdf_path, format="A4", print_background=True, prefer_css_page_size=True,
                       margin={"top": "12mm", "bottom": "14mm", "left": "10mm", "right": "10mm"},
                       display_header_footer=True, header_template="<span></span>",
                       footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#57606a">'
                                       '<span class="pageNumber"></span></div>')
        widths = {}
        if measure:
            for src, width in await page.eval_on_selector_all(
                    "img", "els => els.map(e => [e.getAttribute('src'), e.getBoundingClientRect().width])"):
                if src and width:
                    key = src[3:] if src.startswith("../") else src
                    widths[key] = max(widths.get(key, 0), width)
        await browser.close()
        return widths


def marker_pages(pdf_path):
    pages = {}
    for number, page in enumerate(PdfReader(pdf_path).pages, start=1):
        for found in re.findall(r"ZQX(\d+)XQZ", re.sub(r"\s+", "", page.extract_text() or "")):
            pages.setdefault(int(found), number)
    return pages


def check_links(pdf_path):
    bad = 0
    for page in PdfReader(pdf_path).pages:
        for annot in page.get("/Annots") or []:
            action = annot.get_object().get("/A") or {}
            uri = str(action.get("/URI", ""))
            if uri.startswith("file:"):
                bad += 1
    return bad


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=os.path.join(BUILD, "informe.pdf"))
    args = parser.parse_args()
    os.makedirs(BUILD, exist_ok=True)
    html_path = os.path.join(BUILD, "informe.html")
    out = os.path.abspath(args.out)

    # Pasada 1: con marcas invisibles en cada titulo y "000" en el indice, para que el
    # indice ocupe lo mismo que en la pasada final.
    content, headings = convert(markers=True)
    open(html_path, "w", encoding="utf-8").write(page_html(build_toc(content)))
    draft = os.path.join(BUILD, "borrador.pdf")
    shown = asyncio.run(print_pdf(html_path, draft, measure=True))
    found = marker_pages(draft)
    pages = {anchor: found[i] for i, anchor in enumerate(headings) if i in found}
    missing = [a for i, a in enumerate(headings) if i not in found]

    # Pasada 2: sin marcas y con los numeros de pagina.
    content, _ = convert(markers=False)
    content = optimize_images(content, shown)
    section_pages = {}
    for match in re.finditer(r'<section id="([^"]+)"[^>]*>(?:\s*<div[^>]*></div>)*\s*<h[1-6][^>]*id="([^"]+)"', content):
        if match.group(2) in pages:
            section_pages[match.group(1)] = pages[match.group(2)]
    pages.update(section_pages)
    open(html_path, "w", encoding="utf-8").write(page_html(build_toc(content, pages)))
    asyncio.run(print_pdf(html_path, out))
    os.remove(draft)

    total = len(PdfReader(out).pages)
    print(f"PDF: {os.path.relpath(out, ROOT)} ({total} paginas)")
    print(f"Titulos ubicados: {len(headings) - len(missing)} de {len(headings)}")
    if missing:
        print("Sin pagina (revisar): " + ", ".join(missing[:10]) + (" ..." if len(missing) > 10 else ""))
    bad = check_links(out)
    print("Enlaces file://: " + ("ninguno" if not bad else str(bad)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
