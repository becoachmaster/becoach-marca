#!/usr/bin/env python3
"""Lleva el manual de marca a cada proyecto de BeCoach.

Cada destino tiene un BLOQUE DE MARCA entre dos marcas de comentario:
    /* marca:inicio … */  …  /* marca:fin */        (CSS, SCSS)
    <!-- marca:inicio … -->  …  <!-- marca:fin -->  (Markdown, HTML)
Este script reescribe solo lo que hay entre las marcas, con los valores de tokens/tokens.json traducidos
a los nombres que usa cada proyecto. El resto del archivo es del proyecto y no se toca.
También copia los logos y favicons, y al final corre el sincronizador de cristal (reels y posts).

Uso:
  python scripts/distribuir.py             escribe los bloques y copia los archivos
  python scripts/distribuir.py --revisar   solo dice qué está desactualizado (no escribe nada)

Nunca edites un bloque de marca a mano en un proyecto: cambia el manual y corre este script.
"""
import argparse
import filecmp
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
URL = "https://marca.becoach.pro"
PLAT = Path(r"C:\Dev\becoach-platform")
OD = Path(r"C:\Users\fredy\OneDrive\Documents\Programacion")
SKILLS = Path(r"C:\Users\fredy\.claude\skills")

sys.path.insert(0, str(RAIZ / "scripts"))
from construir import cargar, version_manual  # noqa: E402

DATOS, CRUDOS, C, O, ROLES = cargar()   # C = valores en tema claro, O = en tema oscuro
VER = version_manual()
SUPERFICIE_OSCURA = O["superficie"]   # #1A2442
BORDE_OSCURO = O["borde"]             # #2A3658


def rgb(hexa):
    h = hexa.lstrip("#")
    return ", ".join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))


# ---------------------------------------------------------------------------
# Equivalencias de la versión 1 (tierra y café) a la 2 (azul). Fuente: manual/migracion.md.
# Los oscuros conservan su orden de luminosidad: grafito → azul, carbón → azul bajo, noche → azul noche.
# ---------------------------------------------------------------------------
V1 = {
    "brasa": C["brasa"], "brasa-profunda": C["brasa-profunda"],
    "brasa-clara": C["brasa-alta"], "brasa-oscura": C["brasa-baja"],
    "brasa-tinte": C["azul-bruma"], "brasa-tinte-2": C["niebla"],
    "tostado": C["azul-hielo"], "cafe": C["azul-acero"], "mineral": C["azul"],
    "blanco": C["blanco"], "papel": C["nube"], "arena": C["nube-baja"],
    "hairline": C["linea"], "borde": C["linea"], "borde-2": C["niebla"],
    "humo": C["gris-hielo"], "muted": C["tinta-suave"], "piedra": C["tinta-suave"],
    "grafito": C["azul"], "tinta": C["tinta"], "carbon": C["azul-bajo"],
    "carbon-alto": C["azul"], "noche": C["azul-noche"],
    "success": C["exito"], "info": C["azul-acero"], "warning": C["alerta"], "danger": C["error"],
}


def cab(texto=""):
    return (f"Bloque de marca · manual BeCoach v{VER} · {URL}\n"
            f"Generado por becoach-marca/scripts/distribuir.py. No lo edites aquí: cambia el manual y vuelve a correrlo.{texto}")


# ---------------------------------------------------------------------------
# Generadores: devuelven el contenido que va entre las marcas
# ---------------------------------------------------------------------------
def plataforma_scss():
    l = [f"// {x}" for x in cab().split("\n")]
    l.append("// Paleta del manual (prefijo bc-). Los estilos nuevos usan estos nombres o los de función (abajo).")
    for n, v in C.items():
        if n not in ROLES:
            l.append(f"$bc-{n}: {v};")
    l.append("")
    l.append("// Compatibilidad: nombres de la v1 que el código aún usa, con el valor de la v2 (manual/migracion.md).")
    for n, v in V1.items():
        if f"$bc-{n}:" not in "\n".join(l):
            l.append(f"$bc-{n}: {v};")
    l += ["$bc-success: " + C["exito"] + ";", "$bc-warning: " + C["alerta"] + ";", "$bc-danger: " + C["error"] + ";"]
    l.append(f"$bc-font: {DATOS['type']['families']['sans']};")
    l.append("")
    l.append("// Color por función (los estilos usan ESTOS nombres; ver docs/design-system.md)")
    func = {
        "bg": "nube", "surface": "blanco", "surface-2": "nube-baja", "line": "linea", "line-2": "niebla",
        "text": "tinta", "text-2": "tinta-suave", "text-3": "tinta-suave", "action": "brasa",
        "action-tint": "azul-bruma", "accent-ui": "brasa-profunda",
        "on-action": "tinta", "on-blue": "blanco", "logo": "azul", "acento": "azul-acero",
    }
    for k, v in func.items():
        l.append(f"$bc-{k}: {C[v]}; // {v}")
    return "\n".join(dict.fromkeys(l))  # sin líneas repetidas


def plataforma_css():
    scss = plataforma_scss()
    l = []
    for linea in scss.split("\n"):
        m = re.match(r"\$(bc-[a-z0-9-]+): (.+?);(.*)", linea)
        if m:
            l.append(f"  --{m.group(1)}: {m.group(2)};")
        elif linea.startswith("//"):
            l.append("  /*" + linea[2:] + " */")
        else:
            l.append(linea)
    return ":root {\n" + "\n".join(l) + "\n}"


def css_vars(nombres_extra=None, sangria="  "):
    """Tokens del manual como variables CSS con valor literal (los lee también cristal.py)."""
    l = []
    for n, v in C.items():
        l.append(f"{sangria}--{n}: {v};")
    for t in DATOS["shadow"]["tokens"]:
        l.append(f"{sangria}--{t['name']}: {t['value']};")
    for t in DATOS["radius"]["tokens"]:
        l.append(f"{sangria}--{t['name']}: {t['value']};")
    l.append(f"{sangria}--font-sans: {DATOS['type']['families']['sans']};")
    l.append(f"{sangria}--font-serif: {DATOS['type']['families']['serif']};")
    for k, v in (nombres_extra or {}).items():
        l.append(f"{sangria}--{k}: {v};")
    return "\n".join(l)


def cristal():
    compat = {k: V1[k] for k in ("brasa-clara", "brasa-oscura", "tostado", "cafe", "mineral", "papel", "arena",
                                 "humo", "piedra", "grafito", "carbon", "carbon-alto", "noche")}
    compat.update({"positivo": C["exito"], "info": C["azul-acero"], "aviso": C["alerta"], "negativo": C["error"]})
    cuerpo = ["  /* Manual (nombres oficiales) */", css_vars(),
              "  /* Compatibilidad: nombres de la v1 que aún usan plantillas y scripts (valores de la v2) */"]
    cuerpo += [f"  --{k}: {v};" for k, v in compat.items()]
    return f"/* {cab()} */\n" + "\n".join(cuerpo)


def motor_clases():
    comp = (RAIZ / "tokens" / "componentes.css").read_text(encoding="utf-8").strip()
    return f"/* {cab()} */\n:root {{\n{css_vars()}\n}}\n{comp}"


def consola():
    claro = {
        "font-sans": DATOS["type"]["families"]["sans"],
        "color-app": C["nube"], "color-surface": C["blanco"], "color-surface-alt": C["nube"],
        "color-line": C["linea"], "color-line-strong": C["niebla"], "color-divider": C["nube-baja"],
        "color-hover-line": C["gris-hielo"], "color-chip": C["nube-baja"], "color-chip-ink": C["tinta-suave"],
        "color-ink": C["tinta"], "color-soft": C["tinta-suave"],
        # Brasa solo en la acción principal; el texto encima va en tinta (nunca blanco).
        "color-brand": C["brasa"], "color-brand-strong": C["brasa-baja"], "color-brand-on": C["tinta"],
        # Enlaces, chips y selección: azul (el manual reserva la Brasa para el foco).
        "color-brand-ink": C["azul-acero"], "color-brand-soft": C["azul-bruma"], "color-brand-tint": C["nube-baja"],
        "color-brand-edge": C["azul-acero"], "color-ring": C["azul-bruma"],
        "color-auto": C["azul-acero"], "color-auto-soft": C["azul-bruma"],
        "color-ok": C["exito"], "color-switch": C["azul"], "color-bad": C["error"], "color-warn": C["alerta"],
        "color-rail": C["azul-bajo"], "color-rail-ink": C["blanco"], "color-rail-soft": C["gris-hielo"],
        "color-rail-cap": C["gris-hielo"], "color-rail-line": BORDE_OSCURO, "color-rail-hover": C["azul"],
        "color-rail-card": SUPERFICIE_OSCURA,
        "radius-lg": DATOS_RADIO("radius-sm"), "radius-2xl": DATOS_RADIO("radius-md"),
    }
    oscuro = {
        "color-app": C["azul-noche"], "color-surface": O["fondo"], "color-surface-alt": SUPERFICIE_OSCURA,
        "color-line": BORDE_OSCURO, "color-line-strong": C["azul-alto"], "color-divider": SUPERFICIE_OSCURA,
        "color-hover-line": C["azul-luz"], "color-chip": SUPERFICIE_OSCURA, "color-chip-ink": C["gris-hielo"],
        "color-ink": C["nube"], "color-soft": C["gris-hielo"],
        "color-brand": C["brasa"], "color-brand-strong": C["brasa-alta"], "color-brand-on": C["tinta"],
        "color-brand-ink": C["azul-hielo"], "color-brand-soft": C["azul"], "color-brand-tint": SUPERFICIE_OSCURA,
        "color-brand-edge": C["azul-luz"], "color-ring": C["azul-alto"],
        "color-auto": C["azul-hielo"], "color-auto-soft": C["azul"],
        "color-switch": C["azul-luz"],
        "color-rail": C["azul-noche"], "color-rail-line": SUPERFICIE_OSCURA, "color-rail-hover": O["fondo"],
        "color-rail-card": O["fondo"],
    }
    a = "\n".join(f"  --{k}: {v};" for k, v in claro.items())
    b = "\n".join(f"  --{k}: {v};" for k, v in oscuro.items())
    return (f"/* {cab()} */\n@theme {{\n{a}\n}}\n"
            f"[data-theme=\"dark\"] {{\n{b}\n}}")


def DATOS_RADIO(nombre):
    v = next(t["value"] for t in DATOS["radius"]["tokens"] if t["name"] == nombre)
    return f"{int(v.rstrip('px')) / 16:g}rem"


def paleta_skill():
    filas = [f"| `{n}` | `{C[n]}` | {CRUDOS[n]['usage']} |" for n in C if n not in ROLES]
    return "\n".join([
        f"<!-- {cab()} -->",
        f"**Marca:** manual BeCoach v{VER} — {URL} (índice para IA: {URL}/llms.txt; local: `C:\\Dev\\becoach-marca`).",
        "Si algo de esta skill choca con el manual, manda el manual.",
        "",
        "| Token | Hex | Uso |", "|---|---|---|", *filas, "",
        "Reglas: logo azul (blanco sobre oscuro), nunca en Brasa · Brasa una sola vez por pieza, texto encima en tinta · "
        "degradados de dos tonos de la misma familia (azul con azul, Brasa con Brasa) · fondos oscuros azul → azul noche "
        "con brillo de azul luz, nunca planos · contraste 4.5:1 · Manrope; Fraunces itálica solo en citas · radio máximo 28 px.",
    ])


# ---------------------------------------------------------------------------
# Destinos
# ---------------------------------------------------------------------------
BLOQUES = [
    ("Plataforma · tokens SCSS (app.becoach.pro)", PLAT / "packages/tokens/tokens.scss", plataforma_scss),
    ("Plataforma · tokens CSS (becoach.pro, Astro)", PLAT / "packages/tokens/tokens.css", plataforma_css),
    ("Cristal (gráficos de video, montaje, reels, posts)", PLAT / "packages/cristal/cristal.css", cristal),
    ("Clases · motor de diapositivas", OD / "becoach-masterclasses/becoach-clases/motor/deck.css", motor_clases),
    ("Consola (panel.flowork.online)", OD / "becoach-flujos/panel/src/index.css", consola),
    ("Skill crear-post", SKILLS / "crear-post/SKILL.md", paleta_skill),
    ("Skill becoach-marketing · brand-context", SKILLS / "becoach-marketing/skills/brand-context/SKILL.md", paleta_skill),
    ("Skill becoach-marketing · tokens claros", SKILLS / "becoach-marketing/skills/references/tokens-light.md", paleta_skill),
    ("Skill becoach-marketing · tokens oscuros", SKILLS / "becoach-marketing/skills/references/tokens-dark.md", paleta_skill),
    ("crear-post · estilo visual (IdeasAContenio)", OD / "IdeasAContenio/conocimiento/estilo-visual.md", paleta_skill),
    ("Skill motion-graficos (plataforma)", PLAT / ".claude/skills/motion-graficos/SKILL.md", paleta_skill),
    ("Skill resumen-youtube (plataforma)", PLAT / ".claude/skills/resumen-youtube/SKILL.md", paleta_skill),
]

PNG = RAIZ / "assets/logos/png"
SVG = RAIZ / "assets/logos"
COPIAS = [
    # Plataforma: app.becoach.pro
    (PNG / "becoach-azul-400.png", PLAT / "apps/app/src/assets/images/logo-dark.png"),
    (PNG / "becoach-blanco-400.png", PLAT / "apps/app/src/assets/images/logo-light.png"),
    (PNG / "isotipo-azul-80.png", PLAT / "apps/app/src/assets/images/logo-sm.png"),
    (PNG / "favicon.ico", PLAT / "apps/app/src/assets/images/favicon.ico"),
    (PNG / "favicon.ico", PLAT / "apps/app/public/favicon.ico"),
    (PNG / "isotipo-azul-80.png", PLAT / "apps/app/public/favicon.png"),
    (PNG / "isotipo-azul-192.png", PLAT / "apps/app/public/logo192.png"),
    (PNG / "isotipo-azul-512.png", PLAT / "apps/app/public/logo512.png"),
    (SVG / "becoach-azul.svg", PLAT / "apps/app/src/assets/images/becoach-azul.svg"),
    (SVG / "becoach-blanco.svg", PLAT / "apps/app/src/assets/images/becoach-blanco.svg"),
    # Plataforma: becoach.pro (Astro)
    (SVG / "becoach-blanco.svg", PLAT / "apps/web/public/marca/becoach-blanco.svg"),
    (SVG / "becoach-azul.svg", PLAT / "apps/web/public/marca/becoach-azul.svg"),
    (SVG / "isotipo-azul.svg", PLAT / "apps/web/public/marca/isotipo-azul.svg"),
    (PNG / "favicon.ico", PLAT / "apps/web/public/favicon.ico"),
    (PNG / "isotipo-azul-80.png", PLAT / "apps/web/public/favicon.png"),
    (PNG / "isotipo-azul-180.png", PLAT / "apps/web/public/apple-touch-icon.png"),
    # Logos SVG oficiales junto a los tokens y al cristal, para quien los necesite sin internet
    *[(SVG / f, PLAT / "packages/tokens/logos" / f) for f in
      ("becoach-azul.svg", "becoach-blanco.svg", "becoach-una-tinta.svg", "isotipo-azul.svg", "isotipo-blanco.svg")],
    *[(SVG / f, PLAT / "packages/cristal/logos" / f) for f in
      ("becoach-azul.svg", "becoach-blanco.svg", "isotipo-azul.svg", "isotipo-blanco.svg")],
    # Hoja completa (tokens + clases del manual) para páginas sueltas: landings y kits
    (RAIZ / "tokens/becoach.css", PLAT / "packages/tokens/becoach-manual.css"),
    (RAIZ / "tokens/tokens.json", PLAT / "packages/tokens/tokens.json"),
    # Consola: isotipo oficial (blanco en el riel oscuro, azul en la entrada)
    (SVG / "isotipo-azul.svg", OD / "becoach-flujos/panel/public/marca/isotipo-azul.svg"),
    (SVG / "isotipo-blanco.svg", OD / "becoach-flujos/panel/public/marca/isotipo-blanco.svg"),
    # Tabla de migración v1 → v2 que usa el constructor de clases
    (RAIZ / "scripts/migrar_v1.py", OD / "becoach-masterclasses/becoach-clases/scripts/migrar_v1.py"),
]

MARCAS = {
    "css": (re.compile(r"/\* marca:inicio[^*]*\*/\n?(.*?)\n?[ \t]*/\* marca:fin \*/", re.S), "/* marca:inicio */\n{}\n/* marca:fin */"),
    "md": (re.compile(r"<!-- marca:inicio[^>]*-->\n?(.*?)\n?[ \t]*<!-- marca:fin -->", re.S), "<!-- marca:inicio -->\n{}\n<!-- marca:fin -->"),
}


def tipo(ruta):
    return "md" if ruta.suffix in (".md", ".html") else "css"


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--revisar", action="store_true", help="solo informa, no escribe")
    a = ap.parse_args()
    pend = 0

    print("Bloques de marca:")
    for nombre, ruta, gen in BLOQUES:
        if not ruta.is_file():
            print(f"  falta  {nombre}: no existe {ruta}")
            continue
        texto = ruta.read_text(encoding="utf-8")
        patron, molde = MARCAS[tipo(ruta)]
        m = patron.search(texto)
        if not m:
            print(f"  sin bloque  {nombre}: el archivo no tiene bloque de marca (agrega las marcas marca:inicio / marca:fin)")
            pend += 1
            continue
        nuevo = gen()
        if m.group(1) == nuevo:
            print(f"  al dia  {nombre}")
            continue
        pend += 1
        if a.revisar:
            print(f"  pendiente  {nombre}: desactualizado")
            continue
        inicio = texto[:m.start()]
        ruta.write_text(inicio + molde.format(nuevo) + texto[m.end():], encoding="utf-8", newline="\n")
        print(f"  escrito  {nombre}")

    print("Archivos:")
    for src, dst in COPIAS:
        if dst.is_file() and filecmp.cmp(src, dst, shallow=False):
            continue
        pend += 1
        if a.revisar:
            print(f"  pendiente  {dst}")
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        print(f"  copiado  {dst}")

    sinc = PLAT / "packages/cristal/sincronizar.py"
    if sinc.is_file():
        print("Cristal → clases-a-contenido:")
        subprocess.run([sys.executable, str(sinc)] + (["--revisar"] if a.revisar else []))

    if a.revisar:
        print(f"\n{pend} pendiente(s)." if pend else "\nTodo al día con el manual.")
        sys.exit(1 if pend else 0)
    print("\nListo. Los despliegues (app, web, Consola) los haces tú; los proyectos no se publican solos.")


if __name__ == "__main__":
    main()
