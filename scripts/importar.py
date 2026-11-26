#!/usr/bin/env python3
"""Trae una nueva exportación del manual desde Claude Design y reconstruye todo.

Flujo para cambiar la marca:
  1. Edita el manual en Claude Design y descarga la carpeta exportada (la que tiene manifest.json).
  2. python scripts/importar.py "C:\\Users\\fredy\\Downloads\\BeCoach_manualMarca\\BeCoach"
  3. Revisa el cambio (git diff), anota la versión en CHANGELOG.md, haz commit y push.
  4. python scripts/distribuir.py   (lleva la marca a cada proyecto)

Uso:  python scripts/importar.py RUTA_DE_LA_EXPORTACION
"""
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    if not (src / "manifest.json").is_file() or not (src / "tokens.json").is_file():
        sys.exit(f"{src} no parece una exportación del manual (faltan manifest.json o tokens.json).")

    origen = RAIZ / "origen"
    if origen.exists():
        shutil.rmtree(origen)
    shutil.copytree(src, origen)

    man = RAIZ / "manual"
    shutil.copy2(src / "README.md", man / "manual.md")
    for f in ("aplicaciones.md", "migracion.md"):
        if (src / f).is_file():
            shutil.copy2(src / f, man / f)
    comp = man / "componentes"
    shutil.rmtree(comp, ignore_errors=True)
    comp.mkdir(parents=True)
    for d in (src / "components").iterdir():
        if (d / "README.md").is_file():
            shutil.copy2(d / "README.md", comp / f"{d.name}.md")

    tok = RAIZ / "tokens"
    shutil.copy2(src / "tokens.json", tok / "tokens.json")
    shutil.copy2(src / "tokens.css", tok / "tokens.css")
    shutil.copy2(src / "components" / "bundle.css", tok / "componentes.css")

    logos = src / "assets" / "Logos"
    for svg in logos.glob("*.svg"):
        shutil.copy2(svg, RAIZ / "assets" / "logos" / svg.name)

    print("Importado. Reconstruyendo…")
    subprocess.run([sys.executable, str(RAIZ / "scripts" / "construir.py")], check=True)
    subprocess.run([sys.executable, str(RAIZ / "scripts" / "logos_png.py")], check=True)
    print("Listo. Revisa con `git diff`, anota la versión en CHANGELOG.md y luego corre scripts/distribuir.py.")


if __name__ == "__main__":
    main()
