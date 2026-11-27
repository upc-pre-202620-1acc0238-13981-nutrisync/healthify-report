"""Busca hojas del PDF con mucho espacio vacio al final.

Sirve para revisar la diagramacion despues de cada exportacion. Por cada hoja mide donde
termina lo impreso (sin contar el numero de pagina) y avisa cuando queda vacia mas de la
parte indicada de la hoja. Junto a cada aviso muestra el comienzo de la hoja siguiente,
que casi siempre es lo que no cupo (una figura, una hoja horizontal, un titulo).

Los finales de capitulo se marcan aparte: ahi el hueco es normal, porque cada documento
empieza en una hoja nueva.

Requisitos:
    pip install pypdfium2 pillow

Uso:
    python tools/check_gaps.py                          # informe-completo.pdf, aviso desde 45 %
    python tools/check_gaps.py README.pdf --umbral 0.5
"""

import argparse
import os
import re
import sys

import pypdfium2 as pdfium

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Titulos que abren un documento nuevo (cada uno empieza en hoja nueva).
CHAPTER_START = re.compile(r"^(STUDENT OUTCOME|OBJETIVOS SMART|CAP[IÍ]TULO [IVX]+|Conclusiones|GLOSARIO|"
                           r"BIBLIOGRAF|ANEXOS)", re.I)
FOOTER = 0.07  # parte inferior de la hoja reservada al numero de pagina
INK = 235      # gris por debajo del cual un pixel cuenta como impreso


def free_fraction(page):
    """Parte de la hoja (0 a 1) que queda vacia debajo de lo ultimo impreso."""
    image = page.render(scale=0.25, grayscale=True).to_pil().convert("L")
    width, height = image.size
    limit = int(height * (1 - FOOTER))
    pixels = image.load()
    for y in range(limit - 1, -1, -1):
        if any(pixels[x, y] < INK for x in range(0, width, 2)):
            return 1 - (y + 1) / limit
    return 1.0


def first_lines(page, count=2):
    text = page.get_textpage().get_text_range()
    # Sin las marcas invisibles de los titulos ni el numero de pagina.
    lines = [re.sub(r"ZQX\d+XQZ", "", l).strip() for l in text.splitlines()]
    lines = [l for l in lines if l and not l.isdigit()]
    return lines[:count]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", nargs="?", default=os.path.join(ROOT, "informe-completo.pdf"))
    parser.add_argument("--umbral", type=float, default=0.45, help="parte vacia minima para avisar (0 a 1)")
    args = parser.parse_args()

    pdf = pdfium.PdfDocument(args.pdf)
    total = len(pdf)
    gaps, chapter_ends = [], []
    for index in range(total):
        page = pdf[index]
        free = free_fraction(page)
        if free < args.umbral or index == total - 1:
            continue
        nxt = pdf[index + 1]
        lines = first_lines(nxt)
        width, height = nxt.get_size()
        kind = "horizontal" if width > height else ""
        entry = (index + 1, free, kind, " | ".join(l[:70] for l in lines))
        if lines and CHAPTER_START.match(lines[0]):
            chapter_ends.append(entry)
        else:
            gaps.append(entry)

    print(f"{os.path.basename(args.pdf)}: {total} hojas, aviso desde {args.umbral:.0%} vacio")
    print(f"\nHojas con hueco ({len(gaps)}):")
    for number, free, kind, nxt in gaps:
        tag = f" -> sigue hoja {kind}" if kind else ""
        print(f"  pag. {number:>3}  {free:4.0%} vacia{tag}\n            siguiente: {nxt}")
    print(f"\nFinales de capitulo, hueco normal ({len(chapter_ends)}): "
          + ", ".join(str(n) for n, *_ in chapter_ends))
    return 0


if __name__ == "__main__":
    sys.exit(main())
