# Manual de marca BeCoach

Fuente única de la marca BeCoach: logo, color, tipografía, superficies, voz y aplicaciones.
Publicado en **https://marca.becoach.pro**. Todo lo que lleve la marca sale de aquí.

| Para | Enlace |
|---|---|
| Personas (ver el manual, bajar logos) | https://marca.becoach.pro |
| Una IA (chat, Proyecto, tarea) | https://marca.becoach.pro/llms.txt |
| El manual entero en un archivo | https://marca.becoach.pro/manual-completo.md |
| Una página web | `<link rel="stylesheet" href="https://marca.becoach.pro/tokens/becoach.css">` |
| Código | `tokens/tokens.json` (fuente) · `tokens.css` · `tokens.scss` · `tokens.js` |

## Qué hay aquí

```
manual/            el manual (manual.md, aplicaciones.md, migracion.md, componentes/*.md)
tokens/            tokens.json (fuente) y lo derivado: tokens.css, tokens.scss, tokens.js, paleta.md, becoach.css, componentes.css
assets/logos/      logos SVG oficiales y png/ (tamaños para web, favicon.ico)
assets/fuentes/    Manrope (variable y estáticas) y Fraunces itálica
componentes/       cada ejemplo del manual como página
origen/            la exportación tal cual de Claude Design (para comparar e importar)
scripts/           importar.py · construir.py · logos_png.py · distribuir.py · migrar_v1.py
llms.txt           índice para IA
manual-completo.md todo el manual junto (generado)
```

## Cambiar la marca

El manual se edita en **Claude Design** (sistema de diseño «BeCoach»). Después:

```powershell
cd C:\Dev\becoach-marca
python scripts\importar.py "C:\ruta\de\la\exportacion\BeCoach"   # trae el manual y reconstruye todo
git diff                                                         # revisa qué cambió
# anota la versión en CHANGELOG.md
git add -A; git commit -m "Manual vX.Y: …"; git push              # publica en marca.becoach.pro
python scripts\distribuir.py                                     # lleva la marca a cada proyecto
```

`python scripts\distribuir.py --revisar` dice qué proyecto quedó desactualizado sin tocar nada.
Los despliegues (app, web, Consola) se hacen aparte, en cada proyecto.

## Cómo llega la marca a cada proyecto

Cada proyecto tiene un **bloque de marca** entre `marca:inicio` y `marca:fin`. `distribuir.py` reescribe solo ese bloque,
con los nombres que usa cada proyecto. **No se edita a mano.**

| Proyecto | Archivo con bloque de marca | Además |
|---|---|---|
| Plataforma app.becoach.pro (React) | `becoach-platform/packages/tokens/tokens.scss` | logos PNG/SVG y favicons en `apps/app` |
| becoach.pro (Astro) | `becoach-platform/packages/tokens/tokens.css` | favicons y `public/marca/*.svg` en `apps/web` |
| Gráficos de video, montaje, reels, posts | `becoach-platform/packages/cristal/cristal.css` | `sincronizar.py` copia el cristal a clases-a-contenido (lo leen los reels y crear-post) |
| Clases (diapositivas) | `becoach-clases/motor/deck.css` (tokens + componentes) | `migrar_v1.py` en `scripts/`; clases 001-006 congeladas en `deck-v1.css` |
| Consola (panel.flowork.online) | `becoach-flujos/panel/src/index.css` | |
| Skills de Claude | `crear-post`, `becoach-marketing` (brand-context, tokens-light/dark), `motion-graficos`, `resumen-youtube`, `IdeasAContenio/conocimiento/estilo-visual.md` | |
| Todas las sesiones de Claude Code | `~/.claude/CLAUDE.md` apunta a este manual | |

Los nombres de la versión 1 (`papel`, `carbon`, `tostado`, `cafe`…) siguen existiendo como alias con el valor nuevo
para no romper estilos viejos. `migrar_v1.py` traduce colores v1 escritos a mano (`--revisar` para solo listar).

## Lo que no se actualiza solo (hacer a mano al cambiar la marca)

- [ ] Plantillas de correo de Supabase (Authentication → Emails) y las de MailerLite / Listmonk
- [ ] Firma de correo (componente FirmaCorreo)
- [ ] Fondo virtual de Zoom (componente FondoZoom)
- [ ] Foto de perfil y portadas de Instagram, TikTok, YouTube, LinkedIn, WhatsApp Business (isotipo azul)
- [ ] Checkout de Wompi (logo y color, si se activa)
- [ ] Kit de marca en HeyGen y en Higgsfield
- [ ] La hoja de estilo en Claude Design y los Proyectos de claude.ai (enlace a `llms.txt` en sus instrucciones)
- [ ] Landings de becoach_web (GitHub Pages): siguen en Bootstrap, sin la marca (ver CHANGELOG)
- [ ] Impresos: aprobar prueba física y anotar CMYK/Pantone en el manual

## Publicación

Repositorio público en GitHub con GitHub Pages (rama `main`, carpeta raíz) y dominio `marca.becoach.pro`
(registro CNAME en el DNS de becoach.pro → `<usuario>.github.io`). No guardes aquí claves, datos de clientes,
precios ni estrategia interna: todo lo de este repositorio es público.
