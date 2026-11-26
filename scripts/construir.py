#!/usr/bin/env python3
"""Construye todo lo derivado del manual a partir de tokens/tokens.json y manual/.

Escribe (no edites estos archivos a mano):
  tokens/tokens.scss       variables SCSS ($azul, $brasa…, roles claros y mapa $tema-oscuro)
  tokens/tokens.js         módulo ES con los mismos valores (gráficos, motores de render)
  tokens/paleta.md         la paleta en una tabla corta, para skills e IA
  tokens/becoach.css       tokens.css + componentes.css + fuentes locales: lo que enlaza una página web
  componentes/<X>/index.html  cada ejemplo del manual como página
  manual-completo.md       todo el manual en un solo archivo (para leerlo de una vez)

tokens/tokens.css y tokens/componentes.css vienen tal cual de Claude Design (scripts/importar.py).

Uso:  python scripts/construir.py
"""
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TOK = RAIZ / "tokens"
URL = "https://marca.becoach.pro"
AVISO = "Generado por scripts/construir.py desde tokens/tokens.json. No lo edites a mano."


def version_manual():
    m = re.search(r"versión ([0-9.]+)", (RAIZ / "manual" / "manual.md").read_text(encoding="utf-8"))
    return m.group(1) if m else "?"


def cargar():
    datos = json.loads((TOK / "tokens.json").read_text(encoding="utf-8"))
    datos["version"] = version_manual()
    crudos = {t["name"]: t for t in datos["color"]["tokens"]}

    def resolver(v, tema):
        if isinstance(v, dict):
            v = v.get(tema, v.get("light"))
        m = re.fullmatch(r"\{([a-z0-9-]+)\}", v)
        if m:
            return resolver(crudos[m.group(1)]["value"], tema)
        return v.upper() if v.startswith("#") else v

    claro = {n: resolver(t["value"], "light") for n, t in crudos.items()}
    oscuro = {n: resolver(t["value"], "dark") for n, t in crudos.items()}
    roles = [n for n, t in crudos.items() if isinstance(t["value"], dict) or str(t["value"]).startswith("{")]
    return datos, crudos, claro, oscuro, roles


def escribir(ruta, texto):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(texto, encoding="utf-8", newline="\n")
    print("  ", ruta.relative_to(RAIZ))


def scss(datos, crudos, claro, oscuro, roles):
    l = [f"// BeCoach · manual de marca v{datos.get('version')} · {URL}", f"// {AVISO}", ""]
    l.append("// Color (tema claro). Los roles cambian en $tema-oscuro.")
    for n, v in claro.items():
        l.append(f"${n}: {v}; // {crudos[n]['usage']}")
    l.append("")
    l.append("$tema-oscuro: (")
    for n in roles:
        l.append(f"  '{n}': {oscuro[n]},")
    l.append(");")
    l.append("")
    for grupo in ("spacing", "radius", "shadow"):
        for t in datos[grupo]["tokens"]:
            l.append(f"${t['name']}: {t['value']}; // {t['usage']}")
    l.append("")
    fam = datos["type"]["families"]
    l.append(f"$font-sans: {fam['sans']};")
    l.append(f"$font-serif: {fam['serif']};")
    return "\n".join(l) + "\n"


def js(datos, claro, oscuro, roles):
    otros = {g: {t["name"]: t["value"] for t in datos[g]["tokens"]} for g in ("spacing", "radius", "shadow")}
    estilos = {s["name"]: {k: v for k, v in s.items() if k not in ("name", "sample", "usage")}
               for g in datos["type"]["groups"] for s in g["styles"]}
    cuerpo = {
        "version": datos.get("version"),
        "url": URL,
        "color": claro,
        "oscuro": {n: oscuro[n] for n in roles},
        **otros,
        "fuentes": datos["type"]["families"],
        "texto": estilos,
    }
    j = json.dumps(cuerpo, ensure_ascii=False, indent=2)
    return f"// BeCoach · manual de marca · {URL}\n// {AVISO}\nexport const marca = {j};\nexport const color = marca.color;\nexport default marca;\n"


def paleta_md(datos, crudos, claro, oscuro, roles):
    l = [f"<!-- {AVISO} -->", f"# Paleta BeCoach (manual v{datos.get('version')})", "",
         f"Manual completo: {URL} · tokens: {URL}/tokens/tokens.json", "",
         "| Token | Claro | Oscuro | Uso |", "|---|---|---|---|"]
    for n, t in crudos.items():
        os_ = oscuro[n] if n in roles else "—"
        l.append(f"| `{n}` | `{claro[n]}` | `{os_}` | {t['usage']} |")
    l += ["", "Reglas: logo azul (blanco sobre oscuro), nunca en Brasa · un solo foco Brasa por pieza · "
          "degradados de dos tonos de la misma familia · texto sobre Brasa en tinta, nunca blanco · contraste 4.5:1."]
    return "\n".join(l) + "\n"


FUENTES = """/* Fuentes locales (Manrope variable 200-800 y Fraunces itálica para citas) */
@font-face { font-family: Manrope; src: url("../assets/fuentes/Manrope.ttf") format("truetype"); font-weight: 200 800; font-display: swap; }
@font-face { font-family: Fraunces; src: url("../assets/fuentes/fraunces-latin.woff2") format("woff2"); font-style: italic; font-weight: 500; font-display: swap; }
"""


def becoach_css():
    t = (TOK / "tokens.css").read_text(encoding="utf-8")
    c = (TOK / "componentes.css").read_text(encoding="utf-8")
    return f"/* BeCoach · {URL} · {AVISO} */\n{FUENTES}\n{t}\n{c}"


PAGINA = """<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} · Marca BeCoach</title>
<link rel="icon" href="../../assets/logos/isotipo-azul.svg">
<link rel="stylesheet" href="../../tokens/becoach.css">
<style>
 body{{margin:0;background:var(--nube);color:var(--tinta);font-family:var(--font-sans)}}
 header{{display:flex;align-items:center;gap:16px;padding:20px 24px;border-bottom:1px solid var(--linea);background:#fff}}
 header img{{height:26px}} header a{{color:var(--azul-acero);font-weight:700;text-decoration:none}}
 main{{max-width:1180px;margin:0 auto;padding:32px 16px}}
 h1{{font:var(--text-web-h2);color:var(--azul);margin:0 0 8px}} .nota{{color:var(--tinta-suave);margin:0 0 24px;max-width:70ch;line-height:1.55}}
 .lienzo{{background:#fff;border:1px solid var(--linea);border-radius:var(--radius-md);overflow:hidden;box-shadow:var(--sombra-claro)}}
 .doc{{margin-top:28px;line-height:1.6;max-width:75ch}}
</style></head>
<body><header><a href="../../"><img src="../../assets/logos/becoach-azul.svg" alt="BeCoach"></a><a href="../../">← Manual</a></header>
<main><h1>{titulo}</h1><p class="nota">{resumen}</p><div class="lienzo">
{fragmento}
</div><div class="doc" id="doc"></div></main>
<script src="https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js"></script>
<script>fetch("../../manual/componentes/{nombre}.md").then(r=>r.ok?r.text():"").then(t=>{{if(t&&window.marked)document.getElementById("doc").innerHTML=marked.parse(t)}}).catch(()=>{{}})</script>
</body></html>
"""


def componentes():
    man = json.loads((RAIZ / "origen" / "manifest.json").read_text(encoding="utf-8"))
    resumen = {c["name"]: c["summary"] for c in man.get("components", [])}
    nombres = []
    for d in sorted((RAIZ / "origen" / "components").iterdir()):
        p = d / "preview.html"
        if not p.is_file():
            continue
        frag = p.read_text(encoding="utf-8")
        frag = re.sub(r"<!--\s*@dsCard[^>]*-->\s*", "", frag)
        escribir(RAIZ / "componentes" / d.name / "index.html",
                 PAGINA.format(titulo=d.name, resumen=resumen.get(d.name, ""), fragmento=frag, nombre=d.name))
        nombres.append(d.name)
    return nombres


def manual_completo(paleta):
    partes = [f"<!-- {AVISO} Fuente: manual/*.md. -->", f"# Manual de marca BeCoach — completo\n\nEnlace permanente: {URL}\n"]
    partes.append((RAIZ / "manual" / "manual.md").read_text(encoding="utf-8"))
    partes.append((RAIZ / "manual" / "aplicaciones.md").read_text(encoding="utf-8"))
    partes.append("# Componentes\n")
    for f in sorted((RAIZ / "manual" / "componentes").glob("*.md")):
        partes.append(re.sub(r"^# ", "## ", f.read_text(encoding="utf-8"), count=1))
    partes.append((RAIZ / "manual" / "migracion.md").read_text(encoding="utf-8"))
    partes.append(re.sub(r"^<!--.*?-->\n", "", paleta))
    return "\n\n".join(p.strip() for p in partes) + "\n"


def main():
    datos, crudos, claro, oscuro, roles = cargar()
    print("Construyendo:")
    escribir(TOK / "tokens.scss", scss(datos, crudos, claro, oscuro, roles))
    escribir(TOK / "tokens.js", js(datos, claro, oscuro, roles))
    pal = paleta_md(datos, crudos, claro, oscuro, roles)
    escribir(TOK / "paleta.md", pal)
    escribir(TOK / "becoach.css", becoach_css())
    n = componentes()
    escribir(RAIZ / "manual-completo.md", manual_completo(pal))
    print(f"Listo: {len(claro)} colores, {len(roles)} roles, {len(n)} componentes.")


if __name__ == "__main__":
    main()
