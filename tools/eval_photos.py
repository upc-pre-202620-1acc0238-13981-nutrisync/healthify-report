"""Calcula las metricas de la evaluacion del reconocimiento de comidas por foto (seccion 4.3.4).

Lee un CSV con una fila por foto (por defecto docs/evaluation/meal-photo-results.csv) y
muestra: identificacion del alimento, error absoluto en gramos, error porcentual y la
proporcion de fotos dentro del umbral de aceptacion.

Columnas usadas: foto, identificacion (correcta / parcial / incorrecta...), g_ref,
g_propuesto, confianza_pct.

Uso:
    python tools/eval_photos.py
    python tools/eval_photos.py ruta/al/resultados.csv --umbral 25
"""

import argparse
import csv
import os
import statistics
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT = os.path.join(ROOT, "docs", "evaluation", "meal-photo-results.csv")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", nargs="?", default=DEFAULT)
    parser.add_argument("--umbral", type=float, default=25.0, help="error maximo aceptado, en %%")
    parser.add_argument("--meta", type=float, default=70.0, help="%% de fotos que debe cumplir el umbral")
    args = parser.parse_args()

    rows = list(csv.DictReader(open(args.csv, encoding="utf-8-sig")))
    if not rows:
        sys.exit("El CSV no tiene filas.")

    errors, percents = [], []
    for row in rows:
        ref, est = float(row["g_ref"]), float(row["g_propuesto"])
        errors.append(est - ref)
        percents.append(abs(est - ref) / ref * 100)
        row["_pct"] = percents[-1]

    kinds = {}
    for row in rows:
        kind = row["identificacion"].split(" ")[0]
        kinds[kind] = kinds.get(kind, 0) + 1

    absolute = [abs(e) for e in errors]
    within = sum(p <= args.umbral for p in percents)
    n = len(rows)
    print(f"Fotos evaluadas: {n}")
    print("Identificacion: " + ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))
    print(f"Error absoluto en gramos: media {statistics.mean(absolute):.1f} g, mediana {statistics.median(absolute):.1f} g")
    print(f"Error porcentual: media {statistics.mean(percents):.1f} %, mediana {statistics.median(percents):.1f} %")
    print(f"Sesgo (estimado - referencia): media {statistics.mean(errors):+.1f} g")
    print(f"Fotos con error <= {args.umbral:.0f} %: {within} de {n} ({within / n * 100:.0f} %); "
          f"meta {args.meta:.0f} %: {'cumple' if within / n * 100 >= args.meta else 'no cumple'}")
    confidence = {}
    for row in rows:
        confidence.setdefault(row["identificacion"].split(" ")[0], []).append(float(row["confianza_pct"]))
    print("Confianza media por resultado: " + ", ".join(f"{k} {statistics.mean(v):.0f} %" for k, v in sorted(confidence.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
