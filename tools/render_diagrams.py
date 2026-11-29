"""Genera localmente los PNG de los diagramas por bounded context del capitulo 2.

Antes, el informe cargaba estos diagramas desde plantuml.com/proxy a partir de la rama
develop. Eso fallaba sin red y mostraba diagramas de clases con todos los miembros, que
en una pagina A4 no se leian. Este script:

  1. Lee los .puml de docs/ (fuente completa, no se modifica).
  2. Para los diagramas de clases genera una vista reducida: deja las clases, sus
     relaciones y los metodos publicos con la firma acortada (solo tipos de parametros,
     sin tipo de retorno; en Domain, solo el nombre del metodo). Quita atributos privados y protegidos, notas y propiedades
     fuera de la capa Domain. Si una clase tiene muchos miembros, muestra los primeros
     y una linea "y N mas". Tambien quita los paquetes marcados <<external>> (tipos de
     otras capas o de Shared), los comandos, consultas, eventos y errores en Domain, los
     recursos y ensambladores en Interfaces, las relaciones que llegan a ellos y las
     etiquetas de las flechas. El diagrama completo sigue en docs/.
  3. Renderiza con PlantUML local (sin servidor) y guarda los PNG en
     assets/img/artifacts/class/ y assets/img/artifacts/database/, siempre derechos. Los
     diagramas anchos se imprimen en una hoja horizontal (clase "pagina-horizontal" del
     informe, ver tools/build_md.py).

Requisitos: Java 11+ y plantuml.jar (https://plantuml.com/download). Graphviz es
opcional: si no esta instalado, se usa el motor Smetana que trae PlantUML.
Los diagramas de componentes de cada bounded context no se generan aqui: el informe usa
los de Structurizr (docs/c4-diagrams/structurizr/workspace.dsl).

Uso:
    python tools/render_diagrams.py                       # todos
    python tools/render_diagrams.py --only iam            # un bounded context
    python tools/render_diagrams.py --jar C:/tools/plantuml.jar
    python tools/render_diagrams.py --keep-puml           # guarda el .puml reducido en build/diagrams/

La ruta del jar se toma de --jar, de la variable PLANTUML_JAR o de tools/plantuml.jar.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
OUT = os.path.join(ROOT, "assets", "img", "artifacts")

CONTEXTS = ["intake-body-response", "monitoring-adherence", "care-relationship",
            "nutritional-care", "iam", "food-catalog"]
LAYERS = ["domain", "application", "infrastructure", "interfaces"]

# Cuantos miembros se muestran por clase antes de cortar con "y N mas".
MAX_MEMBERS = {"domain": 7, "application": 6, "infrastructure": 5, "interfaces": 6}
MAX_ENUM_VALUES = 6
# Paquetes cuyas clases se muestran solo con su nombre.
NAMES_ONLY_PACKAGES = {"Model.ValueObjects", "Repositories"}

# Paquetes que la vista reducida omite. Sus tipos (comandos, consultas, eventos, errores,
# recursos y ensambladores) ya se listan en las tablas de cada capa del capitulo 2. En
# Application se omiten las interfaces de los servicios; si una implementacion no declara
# metodos propios, muestra los de la interfaz que implementa (ver interface_members).
OMITTED_PACKAGES = {
    "domain": {"Model.Commands", "Model.Queries", "Model.Events", "Model.Errors"},
    "application": {"CommandServices", "QueryServices"},
    "infrastructure": set(),
    "interfaces": {"REST.Resources", "REST.Transform"},
}

TYPE_START = re.compile(r"^\s*(abstract\s+class|abstract|class|interface|enum|record|struct|entity)\s+.*\{\s*$")
METHOD = re.compile(r"^(?P<prefix>[+]\s*(\{static\}\s*|\{abstract\}\s*)?)(?P<name>[\w<>]+)\s*\((?P<args>[^)]*)\)")
RELATION = re.compile(r'^\s*"?([A-Za-z_]\w*)"?\s*(?:"[^"]*"\s*)?([-.*o<>|#x+}{\[\]\w]*?(?:--|\.\.)[-.*o<>|#x+}{\[\]\w]*)\s*(?:"[^"]*"\s*)?"?([A-Za-z_]\w*)"?\s*(?::.*)?$')
CANCELLATION = {"ct", "cancellationToken", "CancellationToken"}

# Lineas de estilo que se agregan a cada diagrama de clases reducido.
CLASS_STYLE = [
    "set separator none",
    "skinparam dpi 150",
    "skinparam shadowing false",
    "skinparam defaultFontSize 14",
    "skinparam nodesep 25",
    "skinparam ranksep 35",
    "skinparam classFontStyle bold",
    "skinparam packageTitleAlignment left",
]


def short_args(args):
    """'command: LogMealCommand, ct' -> 'LogMealCommand'. Sin argumentos queda vacio."""
    parts = []
    for arg in [a.strip() for a in args.split(",") if a.strip()]:
        if ":" in arg:
            name, kind = [x.strip() for x in arg.split(":", 1)]
            if name in CANCELLATION or kind in CANCELLATION:
                continue
            parts.append(kind)
        elif arg not in CANCELLATION:
            parts.append(arg)
    return ", ".join(parts)


def reduce_member(line, layer, type_name):
    """Devuelve el miembro acortado, o None si se oculta."""
    text = line.strip()
    if not text or text.startswith(("'", "--", "..", "==", "__")):
        return None
    if text[0] in "-#~":
        return None  # privado, protegido o de paquete
    method = METHOD.match(text)
    if method:
        name = method.group("name")
        if name == type_name:
            return None  # constructor
        args = "" if layer == "domain" else short_args(method.group("args"))  # en Domain basta el nombre
        return f"{method.group('prefix').replace(' ', '')}{name}({args})"
    if text.startswith("+"):
        # Propiedad publica: solo se muestra en Domain, y sin el tipo.
        if layer != "domain":
            return None
        return text.split(":", 1)[0].replace(" ", "")
    return text  # valor de un enum


DECLARATION = re.compile(r"^\s*(?:abstract\s+class|abstract|class|interface|enum|record|struct|entity)\s+([A-Za-z_][\w]*)\b")


def grid_links(groups):
    """Enlaces ocultos que acomodan las clases en una grilla.

    Sin relaciones entre si, Graphviz pone todas las clases de un paquete en una sola fila
    y el diagrama queda diez veces mas ancho que alto. Aqui cada paquete reparte sus
    clases en columnas, y los paquetes se apilan uno debajo de otro: el primer elemento de
    cada paquete queda debajo de la ultima fila del paquete anterior."""
    links = []
    heads = []
    for names in groups:
        names = list(dict.fromkeys(names))
        if not names:
            continue
        heads.append(names)
        cols = min(len(names), max(1, round(len(names) ** 0.5 * 0.9)))
        links += [f"{names[i]} -[hidden]down- {names[i + cols]}" for i in range(len(names) - cols)]
    step = 1
    for i in range(len(heads) - step):
        upper, lower = heads[i], heads[i + step]
        cols = min(len(upper), max(1, round(len(upper) ** 0.5 * 0.9)))
        bottom = upper[(len(upper) - 1) // cols * cols]  # primer elemento de la ultima fila
        links.append(f"{bottom} -[hidden]down- {lower[0]}")
    return links


def interface_members(source):
    """Miembros de cada tipo y que interfaz implementa cada clase, de todo el archivo.

    Sirve para que una implementacion sin metodos propios muestre los de su interfaz
    cuando el paquete de interfaces se omite."""
    members, current = {}, None
    for line in source.splitlines():
        stripped = line.strip()
        if current is None:
            found = DECLARATION.match(line)
            if found and stripped.endswith("{"):
                current = found.group(1)
                members[current] = []
        elif stripped == "}":
            current = None
        else:
            members[current].append(line)
    realizes = {}
    for left, right in re.findall(r"^\s*(\w+)\s*\.\.\|>\s*(\w+)", source, re.M):
        realizes.setdefault(left, right)
    return members, realizes


def reduce_class_diagram(source, layer):
    out, members, in_type, in_note = [], [], False, False
    groups, stack = [], []  # clases por paquete, en el orden del archivo
    relations = []
    package_names = []
    all_members, realizes = interface_members(source)
    type_name, is_enum = "", False
    external, skip_depth = set(), 0
    for raw in source.splitlines():
        line = raw.rstrip()
        stripped = line.strip()
        if skip_depth:
            skip_depth += stripped.count("{") - stripped.count("}")
            found = DECLARATION.match(line)
            if found:
                external.add(found.group(1))
            continue
        package = re.match(r'^package\s+"([^"]+)"', stripped)
        if package and stripped.endswith("{") and (
                "<<external>>" in stripped or package.group(1) in OMITTED_PACKAGES[layer]
                or package.group(1).endswith(".Resources")):  # textos localizados
            skip_depth = 1
            continue
        if not stack and not in_type and re.match(
                r"^(abstract\s+class|abstract|class|interface|enum|record)\b", stripped):
            # Tipo declarado fuera de todo paquete: en estos diagramas es siempre un tipo
            # de .NET o de una biblioteca (ILogger, IStringLocalizer<T>...).
            if stripped.endswith("{"):
                skip_depth = 1
            continue
        if in_note:
            if stripped.lower().startswith("end note"):
                in_note = False
            continue
        if not in_type and re.match(r"^note\b", stripped, re.I):
            if ":" not in stripped.split("note", 1)[1]:
                in_note = True  # nota de varias lineas
            continue
        if stripped.startswith("skinparam linetype"):
            continue  # ortho produce lineas superpuestas en diagramas grandes
        if in_type:
            if stripped == "}":
                if not members and type_name in realizes:
                    for raw_member in all_members.get(realizes[type_name], []):
                        member = reduce_member(raw_member, layer, type_name)
                        if member and member not in members:
                            members.append(member)
                limit = MAX_ENUM_VALUES if is_enum else MAX_MEMBERS[layer]
                if package_names and package_names[-1] in NAMES_ONLY_PACKAGES:
                    limit = 0
                shown = members[:limit]
                indent = re.match(r"^\s*", line).group(0) + "  "
                out.extend(indent + m for m in shown)
                if limit and len(members) > limit:
                    out.append(f"{indent}.. y {len(members) - limit} más ..")
                out.append(line)
                in_type = False
                continue
            member = reduce_member(line, layer, type_name)
            if member and member not in members:
                members.append(member)
            continue
        if re.match(r"^package\b", stripped) and stripped.endswith("{"):
            stack.append([])
            groups.append(stack[-1])
            package_names.append(package.group(1) if package else "")
        elif stripped == "}" and stack:
            stack.pop()
            package_names.pop()
        declaration = DECLARATION.match(line)
        if declaration:
            name = declaration.group(1)
            (stack[-1] if stack else groups.append([]) or groups[-1]).append(name)
            if not stripped.endswith("{") and name in realizes:
                # Implementacion declarada sin cuerpo: se le ponen los metodos de su interfaz.
                inherited = []
                for raw_member in all_members.get(realizes[name], []):
                    member = reduce_member(raw_member, layer, name)
                    if member and member not in inherited:
                        inherited.append(member)
                if inherited:
                    indent = re.match(r"^\s*", line).group(0) + "  "
                    limit = MAX_MEMBERS[layer]
                    out.append(line + " {")
                    out.extend(indent + m for m in inherited[:limit])
                    if len(inherited) > limit:
                        out.append(f"{indent}.. y {len(inherited) - limit} más ..")
                    out.append(line[:len(line) - len(line.lstrip())] + "}")
                    continue
        if TYPE_START.match(line):
            in_type, members = True, []
            is_enum = stripped.startswith("enum")
            name_match = re.match(r"^\s*(?:abstract\s+class|abstract|class|interface|enum|record|struct|entity)\s+\"?([\w.]+)", line)
            type_name = name_match.group(1).split(".")[-1] if name_match else ""
            out.append(line)
            continue
        relation = RELATION.match(line) if not stripped.startswith(("package", "skinparam", "hide", "@")) else None
        if relation:
            left, arrow, right = relation.groups()
            relations.append((left, arrow, right))
            continue
        if stripped.startswith("@enduml"):
            declared = {name for group in groups for name in group}
            for left, arrow, right in relations:
                if left in declared and right in declared:
                    out.append(f"{left} {arrow} {right}")
            out.extend(grid_links(groups))
        out.append(line)
        if stripped.startswith("@startuml"):
            out.extend(CLASS_STYLE)
    return "\n".join(out) + "\n"


def prepare_database_diagram(source):
    """Mismo tamano de letra y resolucion que los diagramas de clases."""
    style = [line for line in CLASS_STYLE if "dpi" in line or "FontSize" in line or "shadowing" in line]
    return re.sub(r"^(@startuml.*)$", lambda m: "\n".join([m.group(1)] + style), source, count=1, flags=re.M)


def find_jar(arg):
    for candidate in (arg, os.environ.get("PLANTUML_JAR"), os.path.join(ROOT, "tools", "plantuml.jar")):
        if candidate and os.path.exists(candidate):
            return candidate
    sys.exit("No se encontró plantuml.jar. Descárgalo de https://plantuml.com/download y "
             "pásalo con --jar, con la variable PLANTUML_JAR o déjalo en tools/plantuml.jar.")


def render(jar, source, target):
    command = ["java", "-Djava.awt.headless=true", "-DPLANTUML_LIMIT_SIZE=20000",
               "-jar", jar, "-tpng", "-pipe", "-charset", "UTF-8"]
    if not shutil.which("dot"):
        command.insert(-5, "-Playout=smetana")
    result = subprocess.run(command, input=source.encode("utf-8"), capture_output=True)
    if result.returncode != 0 or not result.stdout:
        error = result.stderr.decode("utf-8", "replace").strip().splitlines()
        raise RuntimeError(error[-1] if error else "PlantUML no devolvió imagen")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(result.stdout)


def size_of(path):
    with open(path, "rb") as handle:
        header = handle.read(24)
    return int.from_bytes(header[16:20], "big"), int.from_bytes(header[20:24], "big")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--jar")
    parser.add_argument("--only", nargs="+", choices=CONTEXTS)
    parser.add_argument("--keep-puml", action="store_true")
    args = parser.parse_args()
    jar = find_jar(args.jar)

    jobs = []
    for context in args.only or CONTEXTS:
        for layer in LAYERS:
            source = os.path.join(DOCS, "class-diagrams", "backend", context, f"{layer}.puml")
            jobs.append((source, os.path.join(OUT, "class", f"{context}-{layer}.png"), layer))
        jobs.append((os.path.join(DOCS, "database-diagrams", f"{context}.puml"),
                     os.path.join(OUT, "database", f"{context}.png"), "database"))

    failures = 0
    for source, target, kind in jobs:
        text = open(source, encoding="utf-8").read()
        if kind in LAYERS:
            text = reduce_class_diagram(text, kind)
        else:
            text = prepare_database_diagram(text)
        if args.keep_puml:
            kept = os.path.join(ROOT, "build", "diagrams", os.path.relpath(target, OUT)[:-4] + ".puml")
            os.makedirs(os.path.dirname(kept), exist_ok=True)
            with open(kept, "w", encoding="utf-8") as handle:
                handle.write(text)
        try:
            render(jar, text, target)
            width, height = size_of(target)
            print(f"{os.path.relpath(target, ROOT)}: {width}x{height}")
        except RuntimeError as error:
            failures += 1
            print(f"ERROR {os.path.relpath(source, ROOT)}: {error}")
    print(f"{len(jobs) - failures} de {len(jobs)} diagramas generados")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
