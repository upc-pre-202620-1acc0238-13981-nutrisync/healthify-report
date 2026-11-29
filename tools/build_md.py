"""Une el informe en un solo Markdown para exportarlo con la extension Markdown PDF de VS Code.

El README y los diez archivos de report/ se exportaban por separado, y el indice del README
enlazaba a los .md (en el PDF quedaban enlaces file:///C:/Users/...). Este script escribe
informe-completo.md en la raiz del repositorio, con:

  - README.md y report/*.md en orden de lectura, cada documento en una hoja nueva;
  - enlaces internos: "report/xx.md#ancla" y "#ancla" apuntan a un ancla propia de cada
    titulo (<a id="...">), que no depende de como Markdown PDF genera sus ids;
  - rutas de imagen ajustadas a la raiz ("../assets/" pasa a "assets/");
  - el CONTENIDO del README como indice con puntos guia y numero de pagina.

Los estilos del indice, de las marcas y de las hojas horizontales estan en .vscode/print.css,
porque Markdown PDF no aplica un bloque <style> escrito dentro del Markdown.

Los numeros de pagina salen de un PDF ya exportado, asi que el flujo tiene cuatro pasos:

  1. python tools/build_md.py
       Escribe informe-completo.md con "000" en lugar de cada numero de pagina.
  2. En VS Code, abre informe-completo.md y ejecuta "Markdown PDF: Export (pdf)".
  3. python tools/build_md.py --paginas
       Lee informe-completo.pdf, ubica cada titulo por una marca invisible ("ZQX<n>XQZ",
       texto blanco de 1 px) y escribe los numeros en el indice.
  4. Exporta otra vez. El indice ocupa lo mismo, asi que los numeros no se mueven.

El paso 3 necesita pypdf (pip install pypdf). Los pasos 1 y 4 solo usan Python.

El Student Outcome sale en hojas A3 horizontales y los diagramas anchos (bloques
<div class="hoja-horizontal"> de los .md) en A4 horizontal; el resto, en A4 vertical.
"""

import argparse
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_NAME = "informe-completo.md"
ORDER = ["README.md", "01-student-outcome.md", "02-smart-objetives.md", "11-chapter1-introduction.md",
         "12-chapter2-requirements-development-and-software-solution-design.md",
         "13-chapter3-solution-ui-ux-design.md", "14-chapter4-product-implementation-and-validation.md",
         "27-conclusions.md", "28-glossary.md", "29-bibliography.md", "30-annexes.md"]
LANDSCAPE_DOC = "01-student-outcome.md"
PAGE_BREAK = '<div style="page-break-after: always"></div>'

def github_slug(text):
    """Ancla al estilo de GitHub, la que usan los enlaces escritos en los .md."""
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.replace("`", "").replace("*", "").strip().lower()
    text = "".join(c for c in text if c.isalnum() or c in " -_" or unicodedata.category(c).startswith("L"))
    return text.replace(" ", "-")


def ascii_id(text):
    """Id sin tildes ni simbolos, para que el enlace funcione igual en cualquier visor."""
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9_-]", "", text.lower()) or "seccion"


def doc_key(name):
    return os.path.splitext(os.path.basename(name))[0]


def read(name):
    path = os.path.join(ROOT, name) if name == "README.md" else os.path.join(ROOT, "report", name)
    return open(path, encoding="utf-8").read().replace("\r\n", "\n")


def split_fences(text):
    """Devuelve (es_codigo, trozo) para no tocar lo que esta dentro de bloques ``` o ~~~."""
    parts, buf, fence = [], [], None
    for line in text.split("\n"):
        mark = re.match(r"^\s*(```+|~~~+)", line)
        if fence is None and mark:
            parts.append((False, "\n".join(buf)))
            buf, fence = [line], mark.group(1)[0] * 3
        elif fence is not None and line.strip().startswith(fence):
            buf.append(line)
            parts.append((True, "\n".join(buf)))
            buf, fence = [], None
        else:
            buf.append(line)
    parts.append((fence is not None, "\n".join(buf)))
    return parts


HEADING = re.compile(r"^(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$", re.M)


def collect_anchors(docs):
    """Asigna a cada titulo un id unico en todo el informe y guarda la equivalencia por archivo."""
    anchors, used, order = {}, set(), []
    for name, text in docs:
        key = doc_key(name)
        seen = {}
        anchors[(key, "")] = "doc-" + ascii_id(key)
        used.add(anchors[(key, "")])
        for is_code, chunk in split_fences(text):
            if is_code:
                continue
            for m in HEADING.finditer(chunk):
                base = github_slug(m.group(2))
                count = seen.get(base, 0)
                seen[base] = count + 1
                gh = base if count == 0 else f"{base}-{count}"
                new = ascii_id(gh)
                candidate, n = new, 1
                while candidate in used:
                    candidate, n = f"{new}-{n}", n + 1
                used.add(candidate)
                anchors[(key, gh)] = candidate
                order.append(candidate)
    return anchors, order


def rewrite(name, text, anchors, markers, hidden, broken):
    key = doc_key(name)

    def target(doc, frag):
        frag = frag.strip()
        found = anchors.get((doc, frag)) or anchors.get((doc, github_slug(frag)))
        if found is None:
            broken.append(f"{name}: #{frag}" if doc == key else f"{name}: {doc}.md#{frag}")
            return "#" + ascii_id(frag)
        return "#" + found

    def link(m):
        label, dest = m.group(1), m.group(2).strip()
        if not dest:  # "[Enlace del video TB2]()" queda como texto
            return label
        local = re.match(r"^(?:\.\./|\./)?(?:report/)?([\w.-]+)\.md(?:#(.*))?$", dest)
        if local:
            return f"[{label}]({target(local.group(1), local.group(2) or '')})"
        if dest.startswith("#"):
            return f"[{label}]({target(key, dest[1:])})"
        return m.group(0)

    seen = {}

    def heading(m):
        base = github_slug(m.group(2))
        count = seen.get(base, 0)
        seen[base] = count + 1
        anchor = anchors[(key, base if count == 0 else f"{base}-{count}")]
        index = markers.index(anchor)
        css = "pdf-marker oculta" if hidden else "pdf-marker"
        return f'{m.group(1)} <a id="{anchor}"></a><span class="{css}">ZQX{index}XQZ</span>{m.group(2)}'

    out = []
    for is_code, chunk in split_fences(text):
        if is_code:
            out.append(chunk)
            continue
        chunk = re.sub(r"(?<!!)\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]*)\)", link, chunk)
        chunk = re.sub(r'(\]\(|src=")\.\./assets/', r"\1assets/", chunk)
        chunk = HEADING.sub(heading, chunk)
        out.append(chunk)
    return "\n".join(out)


def build_toc(text, pages):
    """Cada enlace del bloque CONTENIDO pasa a una linea con puntos guia y numero de pagina."""
    found = re.search(r"^## .*CONTENIDO\s*$", text, re.M)
    if not found:
        return text
    start = found.start()
    end = text.find(PAGE_BREAK, start)
    end = len(text) if end < 0 else end
    block = text[start:end]

    def line(m):
        label, href = m.group(1), m.group(2)
        page = pages.get(href[1:], "") if pages is not None else "000"
        return (f'<a class="toc-line" href="{href}"><span class="toc-text">{label}</span>'
                f'<span class="toc-fill"></span><span class="toc-page">{page}</span></a>')

    block = re.sub(r"\[([^\]]+)\]\((#[^)]+)\)", line, block)
    return text[:start] + block + text[end:]


def marker_pages(pdf_path):
    from pypdf import PdfReader
    pages = {}
    for number, page in enumerate(PdfReader(pdf_path).pages, start=1):
        for found in re.findall(r"ZQX(\d+)XQZ", re.sub(r"\s+", "", page.extract_text() or "")):
            pages.setdefault(int(found), number)
    return pages


def build(pages=None):
    docs = [(name, read(name)) for name in ORDER]
    anchors, markers = collect_anchors(docs)
    broken, parts, previous = [], [], None
    for name, text in docs:
        text = text.replace('<div class="landscape"></div>', "")
        body = rewrite(name, text, anchors, markers, hidden=pages is not None, broken=broken).strip()
        while body.endswith(PAGE_BREAK):
            body = body[: -len(PAGE_BREAK)].rstrip()
        if name == LANDSCAPE_DOC:
            body = f'<div class="student-outcome">\n\n{body}\n\n</div>'
        # Cada documento empieza en hoja nueva. Antes y despues del Student Outcome no hace
        # falta el salto: pasar a la hoja horizontal y volver ya abre una hoja, y un salto
        # extra dejaria una pagina en blanco.
        if parts and LANDSCAPE_DOC not in (previous, name):
            parts.append(PAGE_BREAK)
        parts.append(f'<a id="{anchors[(doc_key(name), "")]}"></a>\n\n{body}')
        previous = name
    text = "\n\n".join(parts) + "\n"

    numbers = None
    if pages is not None:
        numbers = {anchor: pages[i] for i, anchor in enumerate(markers) if i in pages}
        # Un documento empieza en la pagina de su primer titulo.
        for (key, frag), anchor in anchors.items():
            if frag == "":
                first = next((a for (k, f), a in anchors.items() if k == key and f and a in numbers), None)
                if first:
                    numbers[anchor] = numbers[first]
    # Desde el registro de versiones del README hasta el final, letra de 9 px (.texto-9 en
    # .vscode/print.css). La portada conserva el tamano general.
    start = re.search(r"^## .*REGISTRO DE VERSIONES", text, re.M)
    if start:
        text = f'{text[:start.start()]}<div class="texto-9">\n\n{text[start.start():].rstrip()}\n\n</div>\n'
    return build_toc(text, numbers), markers, broken


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--paginas", nargs="?", const=os.path.join(ROOT, "informe-completo.pdf"),
                        help="PDF exportado con Markdown PDF del que se leen los numeros de pagina "
                             "(por defecto, informe-completo.pdf)")
    parser.add_argument("--out", default=os.path.join(ROOT, OUT_NAME))
    args = parser.parse_args()

    pages = None
    if args.paginas:
        if not os.path.exists(args.paginas):
            sys.exit(f"No existe {args.paginas}. Primero exporta {OUT_NAME} con Markdown PDF.")
        pages = marker_pages(args.paginas)

    text, markers, broken = build(pages)
    open(args.out, "w", encoding="utf-8", newline="\n").write(text)
    print(f"Escrito: {os.path.relpath(args.out, ROOT)} ({len(markers)} titulos)")
    if pages is not None:
        missing = len(markers) - len([i for i in range(len(markers)) if i in pages])
        print(f"Titulos con pagina: {len(markers) - missing} de {len(markers)}")
        print("Exporta otra vez con Markdown PDF para que el indice muestre los numeros.")
    else:
        print("Siguiente paso: exporta el archivo con Markdown PDF y ejecuta este script con --paginas.")
    if broken:
        print(f"Enlaces internos sin destino ({len(broken)}):")
        for item in broken[:20]:
            print("  - " + item)
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
