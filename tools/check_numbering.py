"""Revisa el informe antes de exportarlo.

Comprueba:
  1. Que las figuras y las tablas esten numeradas sin saltos ni repetidos,
     en el orden de lectura (README y luego report/*.md).
  2. Que las referencias cruzadas ("Figura 12", "Tabla 304") apunten a un
     numero que existe.
  3. Que todas las imagenes locales existan.
  4. Que el README no enlace a archivos .md (el PDF unico usa anclas internas).
  5. Cuantas imagenes se cargan desde internet (deberian ser 0 al cerrar).

Uso:
    python tools/check_numbering.py              # revision
    python tools/check_numbering.py --list FILE  # ademas guarda la lista de figuras y tablas

Devuelve 1 si encuentra un error, 0 si todo esta bien.
"""

import argparse
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPTION = re.compile(r'<p class="caption"><strong>(Figura|Tabla) (\d+)</strong><br><em>(.*?)</em></p>')
CROSS_REF = re.compile(r'(?<![>\w])(Figura|Tabla)s? (\d+)(?![\d<])')
MD_IMAGE = re.compile(r'!\[[^\]]*\]\(([^)\s]+)\)')
HTML_IMAGE = re.compile(r'<img[^>]+src="([^"]+)"')
MD_LINK = re.compile(r'(?<!!)\[[^\]]*\]\(([^)\s]+\.md(?:#[^)]*)?)\)')


def report_files():
    files = [os.path.join(ROOT, "README.md")]
    files += sorted(glob.glob(os.path.join(ROOT, "report", "*.md")))
    return files


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", help="archivo donde guardar la lista de figuras y tablas")
    args = parser.parse_args()

    errors, captions, remote = [], [], 0
    texts = {}
    for path in report_files():
        rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
        text = open(path, encoding="utf-8").read()
        texts[rel] = text
        for m in CAPTION.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            captions.append((m.group(1), int(m.group(2)), m.group(3), rel, line))
        base = os.path.dirname(path)
        for src in MD_IMAGE.findall(text) + HTML_IMAGE.findall(text):
            if src.startswith(("http://", "https://")):
                remote += 1
                continue
            local = os.path.normpath(os.path.join(base, src.split("#")[0].replace("%20", " ")))
            if not os.path.exists(local):
                errors.append(f"{rel}: falta la imagen {src}")

    for kind in ("Figura", "Tabla"):
        numbers = [c for c in captions if c[0] == kind]
        expected = 1
        for _, n, _, rel, line in numbers:
            if n != expected:
                errors.append(f"{rel}:{line}: {kind} {n}, se esperaba {expected}")
            expected = n + 1
        existing = {n for _, n, *_ in numbers}
        for rel, text in texts.items():
            body = CAPTION.sub("", text)
            for m in CROSS_REF.finditer(body):
                if m.group(1) == kind and int(m.group(2)) not in existing:
                    line = body.count("\n", 0, m.start()) + 1
                    errors.append(f"{rel}:~{line}: referencia a {kind} {m.group(2)}, que no existe")

    for link in MD_LINK.findall(texts.get("README.md", "")):
        if not link.startswith(("http://", "https://")):
            errors.append(f"README.md: enlace a archivo local {link}")
            break  # una linea basta: el indice entero usa el mismo formato

    figures = sum(1 for c in captions if c[0] == "Figura")
    tables = sum(1 for c in captions if c[0] == "Tabla")
    print(f"Figuras: {figures}  Tablas: {tables}  Imagenes remotas: {remote}")

    if args.list:
        with open(args.list, "w", encoding="utf-8") as out:
            for kind, n, title, rel, line in captions:
                out.write(f"{kind} {n}\t{title}\t{rel}:{line}\n")
        print(f"Lista guardada en {args.list}")

    if errors:
        print(f"\n{len(errors)} problema(s):")
        for e in errors:
            print(" -", e)
        return 1
    print("Sin problemas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
