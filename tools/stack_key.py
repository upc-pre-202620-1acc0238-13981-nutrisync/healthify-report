"""Une cada diagrama C4 exportado de Structurizr con su leyenda en un solo PNG.

Structurizr exporta dos archivos por vista: X.png (el diagrama) y X-key.png (la leyenda).
El informe muestra una sola imagen por figura, asi que este script pega la leyenda
debajo del diagrama, centrada y sobre fondo blanco, y guarda el resultado como
assets/img/artifacts/healthify-X.png. Asi no se agregan figuras ni cambia la numeracion.

Uso:
    python tools/stack_key.py "C:/Users/neva/Desktop/Assets/Capturas"
    python tools/stack_key.py <carpeta> --only SystemContext ContainerDiagram
    python tools/stack_key.py <carpeta> --skip DeploymentDiagram

Requiere Pillow (pip install pillow).
"""

import argparse
import os
import sys

from PIL import Image, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "assets", "img", "artifacts")
GAP = 40  # px entre el diagrama y la leyenda


def flatten(image):
    """Pasa una imagen con transparencia a RGB sobre fondo blanco."""
    if image.mode in ("RGBA", "LA", "P"):
        image = image.convert("RGBA")
        background = Image.new("RGB", image.size, "white")
        background.paste(image, mask=image.split()[-1])
        return background
    return image.convert("RGB")


def trim(image, pad=20):
    """Recorta el margen blanco sobrante (la leyenda de Structurizr trae mucho)."""
    box = ImageChops.difference(image, Image.new("RGB", image.size, "white")).getbbox()
    if not box:
        return image
    left, top, right, bottom = box
    return image.crop((max(left - pad, 0), max(top - pad, 0),
                       min(right + pad, image.width), min(bottom + pad, image.height)))


def stack(diagram_path, key_path):
    diagram = flatten(Image.open(diagram_path))
    if not os.path.exists(key_path):
        return diagram
    key = trim(flatten(Image.open(key_path)))
    if key.width > diagram.width:  # la leyenda nunca es mas ancha que el diagrama
        ratio = diagram.width / key.width
        key = key.resize((diagram.width, round(key.height * ratio)), Image.LANCZOS)
    result = Image.new("RGB", (diagram.width, diagram.height + GAP + key.height), "white")
    result.paste(diagram, (0, 0))
    result.paste(key, ((diagram.width - key.width) // 2, diagram.height + GAP))
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", help="carpeta con los X.png y X-key.png de Structurizr")
    parser.add_argument("--only", nargs="+", help="procesar solo estas vistas")
    parser.add_argument("--skip", nargs="+", default=[], help="vistas que no se tocan")
    args = parser.parse_args()

    names = sorted(f[:-4] for f in os.listdir(args.source)
                   if f.endswith(".png") and not f.endswith("-key.png"))
    if args.only:
        names = [n for n in names if n in args.only]
    done = 0
    for name in names:
        if name in args.skip:
            print(f"omitida: {name}")
            continue
        target = os.path.join(OUT_DIR, f"healthify-{name}.png")
        if not os.path.exists(target):
            print(f"sin uso en el informe, no se copia: {name}")
            continue
        image = stack(os.path.join(args.source, f"{name}.png"),
                      os.path.join(args.source, f"{name}-key.png"))
        image.save(target, optimize=True)
        print(f"{name}: {image.width}x{image.height}")
        done += 1
    print(f"{done} diagrama(s) actualizados en {os.path.relpath(OUT_DIR, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
