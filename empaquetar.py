#!/usr/bin/env python3
"""
Empaqueta el plugin en un ZIP subible a Claude.

El repo ES el plugin: el manifiesto vive en la raíz (.claude-plugin/plugin.json),
así que el ZIP se genera con esa estructura en su raíz — que es justo lo que Claude
espera al subir un plugin como archivo (si plugin.json no está en la raíz del ZIP,
Claude da el error "falta el fichero plugin.json").

Uso:
    python empaquetar.py        # crea gestion-desde-el-dato.zip

Antes de empaquetar conviene ejecutar `python validar_skills.py`.
"""

import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent
SALIDA = BASE / "gestion-desde-el-dato.zip"

# Directorios/ficheros que NO van dentro del plugin (herramientas de repo, metadatos).
EXCLUIR_DIRS = {".git", "__pycache__"}
EXCLUIR_FILES = {
    ".gitignore",
    "validar_skills.py",
    "empaquetar.py",
    SALIDA.name,
    ".DS_Store",
}


def incluir(ruta: Path) -> bool:
    partes = set(ruta.relative_to(BASE).parts)
    if partes & EXCLUIR_DIRS:
        return False
    if ruta.name in EXCLUIR_FILES or ruta.name.endswith(".pyc"):
        return False
    return True


def main() -> int:
    if not (BASE / ".claude-plugin" / "plugin.json").exists():
        print("✗ No encuentro .claude-plugin/plugin.json en la raíz. Aborto.")
        return 1

    if SALIDA.exists():
        SALIDA.unlink()

    n = 0
    with zipfile.ZipFile(SALIDA, "w", zipfile.ZIP_DEFLATED) as z:
        for ruta in sorted(BASE.rglob("*")):
            if not ruta.is_file() or not incluir(ruta):
                continue
            z.write(ruta, ruta.relative_to(BASE))  # ruta relativa → plugin.json en la raíz del ZIP
            n += 1

    print(f"✓ {SALIDA.name} creado ({n} ficheros).")
    print("  .claude-plugin/plugin.json está en la raíz del ZIP. Listo para subir a Claude.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
