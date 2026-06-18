#!/usr/bin/env python3
"""
Valida el plugin y todas las skills del repositorio.
Comprueba:
- El marketplace (.claude-plugin/marketplace.json) y el manifiesto del plugin
  (.claude-plugin/plugin.json) existen y tienen los campos obligatorios.
- Cada skill bajo plugins/*/skills/* tiene SKILL.md con frontmatter (name, description)
  y las cuatro secciones obligatorias (en español).
- El campo 'name' es válido para empaquetar como Agent Skill (minúsculas, números y
  guiones; <= 64 caracteres) y coincide con el nombre de la carpeta.
"""

import json
import re
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parent
SECCIONES_OBLIGATORIAS = ["Cuándo usarla", "Proceso", "Qué necesita", "Resultado"]
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def validar_json(ruta, campos):
    if not ruta.exists():
        return False, f"No existe {ruta.name}"
    try:
        data = json.loads(ruta.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return False, f"JSON inválido: {e}"
    faltan = [c for c in campos if c not in data]
    if faltan:
        return False, f"Faltan campos: {', '.join(faltan)}"
    return True, "OK"


def validar_skill(ruta_skill):
    skill_md = ruta_skill / "SKILL.md"
    if not skill_md.exists():
        return False, "No se encontró SKILL.md"
    contenido = skill_md.read_text(encoding="utf-8")

    if not contenido.startswith("---"):
        return False, "Falta el frontmatter YAML"
    m = re.search(r"^---\n(.*?)\n---", contenido, re.DOTALL)
    if not m:
        return False, "Frontmatter YAML mal formado"
    fm = m.group(1)

    mn = re.search(r"name:\s*(.+)", fm)
    if not mn:
        return False, "Falta 'name' en el frontmatter"
    name = mn.group(1).strip()
    if "description:" not in fm:
        return False, "Falta 'description' en el frontmatter"

    if not NAME_RE.match(name) or len(name) > 64:
        return False, f"'name' no válido para empaquetar: {name!r}"
    if name != ruta_skill.name:
        return False, f"'name' ({name}) no coincide con la carpeta ({ruta_skill.name})"

    faltan = [s for s in SECCIONES_OBLIGATORIAS if f"## {s}" not in contenido]
    if faltan:
        return False, f"Faltan secciones: {', '.join(faltan)}"
    return True, "Válida"


def main():
    print("🔍 Validando el plugin 'gestión desde el dato'\n")
    errores = []

    # 1) Marketplace y manifiesto del plugin
    ok, msg = validar_json(BASE_PATH / ".claude-plugin" / "marketplace.json",
                           ["name", "owner", "plugins"])
    print(f"  {'✓' if ok else '✗'} marketplace.json: {msg}")
    if not ok:
        errores.append(("marketplace.json", msg))

    plugin_dirs = sorted((BASE_PATH / "plugins").glob("*"))
    total = validas = 0
    for plugin in plugin_dirs:
        ok, msg = validar_json(plugin / ".claude-plugin" / "plugin.json",
                               ["name", "description"])
        print(f"  {'✓' if ok else '✗'} {plugin.name}/plugin.json: {msg}")
        if not ok:
            errores.append((f"{plugin.name}/plugin.json", msg))

        print(f"\n📁 {plugin.name}/skills")
        print("-" * 60)
        for skill in sorted((plugin / "skills").glob("*")):
            if not skill.is_dir():
                continue
            total += 1
            ok, msg = validar_skill(skill)
            if ok:
                validas += 1
            else:
                errores.append((skill.name, msg))
            print(f"  {'✓' if ok else '✗'} {skill.name}: {msg}")

    print("\n" + "=" * 60)
    print("\n📊 Resumen:")
    print(f"  Skills totales: {total}")
    print(f"  Válidas:        {validas}")
    print(f"  Con errores:    {len(errores)}")

    if errores:
        print("\n❌ Errores encontrados:")
        for nombre, msg in errores:
            print(f"  - {nombre}: {msg}")
        return 1
    print("\n✅ Plugin y skills válidos. Listo para empaquetar.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
