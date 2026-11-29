"""Renumera figuras y tablas del informe en orden de lectura y corrige las referencias.

Para insertar una figura o tabla nueva, ponle un numero que no exista (por ejemplo,
Figura 9001) y corre este script: asigna los numeros segun la posicion de cada titulo
(README y luego report/*.md) y cambia tambien las menciones "Figura N" y "Tabla N" del
texto que apuntaban al numero viejo.

Uso:
    python tools/renumber.py          # aplica los cambios
    python tools/renumber.py --dry    # solo muestra que cambiaria
"""

import argparse
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPTION = re.compile(r'(<p class="caption"><strong>)(Figura|Tabla) (\d+)(</strong>)')
REFERENCE = re.compile(r'(?<![>\w])(Figura|Tabla)(s?) (\d+)(?![\d<])')


def files():
    return [os.path.join(ROOT, "README.md")] + sorted(glob.glob(os.path.join(ROOT, "report", "*.md")))


def read(path):
    data = open(path, "rb").read()
    return data.decode("utf-8"), b"\r\n" in data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry", action="store_true")
    args = parser.parse_args()

    mapping = {"Figura": {}, "Tabla": {}}
    counters = {"Figura": 0, "Tabla": 0}
    for path in files():
        text, _ = read(path)
        for match in CAPTION.finditer(text):
            kind, old = match.group(2), int(match.group(3))
            counters[kind] += 1
            if old in mapping[kind] and old < 9000:
                sys.exit(f"{os.path.relpath(path, ROOT)}: {kind} {old} aparece dos veces; corrige eso antes")
            mapping[kind][old] = counters[kind]

    changed = {k: {o: n for o, n in v.items() if o != n} for k, v in mapping.items()}
    for kind, pairs in changed.items():
        for old, new in sorted(pairs.items()):
            print(f"{kind} {old} -> {new}")
    if args.dry or not any(changed.values()):
        return 0

    for path in files():
        text, crlf = read(path)
        text = text.replace("\r\n", "\n")
        text = CAPTION.sub(lambda m: f"{m.group(1)}{m.group(2)} {mapping[m.group(2)][int(m.group(3))]}{m.group(4)}", text)

        def fix_reference(m):
            old = int(m.group(3))
            new = mapping[m.group(1)].get(old, old)
            return f"{m.group(1)}{m.group(2)} {new}"

        # Las referencias del texto se cambian fuera de los titulos, que ya estan renumerados.
        parts = re.split(r'(<p class="caption">.*?</p>)', text)
        text = "".join(part if part.startswith('<p class="caption">') else REFERENCE.sub(fix_reference, part)
                       for part in parts)
        if crlf:
            text = text.replace("\n", "\r\n")
        open(path, "wb").write(text.encode("utf-8"))
    print("Listo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
