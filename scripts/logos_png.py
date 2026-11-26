#!/usr/bin/env python3
"""Exporta los logos SVG oficiales a PNG e ICO (assets/logos/png/). Usa Playwright (Chromium).

Uso:  python scripts/logos_png.py
"""
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
LOGOS = RAIZ / "assets" / "logos"
SALIDA = LOGOS / "png"

# (svg, ancho en px, nombre de salida). El alto sale de la proporción del SVG.
TAREAS = [
    ("becoach-azul.svg", 1600, "becoach-azul-1600.png"),
    ("becoach-azul.svg", 400, "becoach-azul-400.png"),
    ("becoach-blanco.svg", 1600, "becoach-blanco-1600.png"),
    ("becoach-blanco.svg", 400, "becoach-blanco-400.png"),
    ("becoach-una-tinta.svg", 1600, "becoach-una-tinta-1600.png"),
    ("isotipo-azul.svg", 1024, "isotipo-azul-1024.png"),
    ("isotipo-azul.svg", 512, "isotipo-azul-512.png"),
    ("isotipo-azul.svg", 192, "isotipo-azul-192.png"),
    ("isotipo-azul.svg", 180, "isotipo-azul-180.png"),
    ("isotipo-azul.svg", 80, "isotipo-azul-80.png"),
    ("isotipo-azul.svg", 32, "isotipo-azul-32.png"),
    ("isotipo-blanco.svg", 512, "isotipo-blanco-512.png"),
]


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        nav = p.chromium.launch(channel="msedge")  # Edge del sistema; no hace falta "playwright install"
        pag = nav.new_page(device_scale_factor=1)
        for svg, ancho, nombre in TAREAS:
            codigo = (LOGOS / svg).read_text(encoding="utf-8")
            pag.set_content(f"<html><body style='margin:0;background:transparent'>"
                            f"<div id='l' style='width:{ancho}px;line-height:0'>{codigo}</div></body></html>")
            pag.evaluate("() => { const s = document.querySelector('svg'); s.removeAttribute('height'); s.setAttribute('width', '100%'); }")
            pag.locator("#l").screenshot(path=str(SALIDA / nombre), omit_background=True)
            print("  ", nombre, Image.open(SALIDA / nombre).size)
        nav.close()
    ico = Image.open(SALIDA / "isotipo-azul-512.png")
    ico.save(SALIDA / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    print("   favicon.ico")


if __name__ == "__main__":
    main()
