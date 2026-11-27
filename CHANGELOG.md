# Cambios del manual de marca

## 2.3 · 2026-11-27

Precisiones de Gio para reels y videos (editadas en Claude Design e importadas aquí; solo texto, sin tokens nuevos).

- **Brasa en reels y videos:** puede repetirse con cuidado (la píldora del subtítulo, la palabra clave, el aro de la
  cámara, el foco de una tarjeta); si todo brilla, nada es foco. La píldora del subtítulo va en Brasa con texto blanco
  a 24 px o más (3.1:1), la única excepción a «sobre Brasa, tinta».
- **Zona de la app** en historias y reels: en los 250 px de arriba y los 340 de abajo solo va video o fondo.
- **La diapositiva nunca va sola en un video:** se intercala con la cámara de Gio o va junto a ella.

Aplicado ese día en:
- clases-a-contenido: el sándwich alterna diapositiva y cámara; todas las plantillas respetan la zona de la app;
  Brasa profunda como texto sobre claro; velos claros en nube (quedaban tonos tierra de la v1).
- `becoach-platform/packages/cristal/marco.md` y su copia en clases-a-contenido.

Ojo: en Claude Design el token `sombra-oscuro` figura como `0 28px 70px #05081240` (opacidad 0.25); el aprobado y el que
usa este repositorio es `rgba(5,8,18,0.55)`. Conviene corregirlo allá antes de la próxima importación.

## 2.2 · 2026-11-26

- **Gráficos y datos:** paleta propia de tres series (`dato-azul`, `dato-brasa` como foco, `dato-turquesa`), cada una
  con su degradado alto → bajo y sus tonos para fondo oscuro, y una escala secuencial de seis azules
  (`dato-escala-0` a `-5`) que se invierte en oscuro. Validada para daltonismo y contraste 3:1.
- **Vidrio:** cuándo se usa (fotos, ilustraciones, contenedores de gráficos sobre azul) y sin formas decorativas de fondo.
- **Diapositivas:** estilo simple, títulos centrados (máx. 800 px por la cámara) o a la izquierda, sin pretítulos.

Aplicado ese día en:
- Clases: `motor/simple.css` (estilo simple para las clases nuevas) usa ya estos valores sobre el bloque de marca de
  `deck.css`. Las 001-006 siguen en la v1.

## 2.1 · 2026-11-26

Manual importado desde Claude Design y centralizado en este repositorio.

- Paleta azul (azul `#1E2A4E`, logo en azul) con la Brasa `#FF5A1F` solo como foco. Estilo Mac limpio.
- Degradados de una sola familia, roles por función (claro/oscuro), colores de estado, CMYK de referencia,
  voz y tono, alianzas y accesibilidad.

Aplicado ese día en:
- Plataforma: tokens (con alias v1), logos y favicons de app.becoach.pro y becoach.pro; logotipo oficial en vez de
  texto en la barra, el pie y las pantallas de acceso; nombre «BeCoach» en los textos; fondo del encabezado de la
  home sin Brasa ni grano.
- Cristal (gráficos de video, montaje, reels, crear-post): fondos azules, degradados de dos tonos, Brasa solo en el foco.
- Clases: motor nuevo con los componentes del manual; plantillas, muestra, catálogo y kit del Proyecto de claude.ai
  en azul. Las clases 001-006 quedan en la v1 (`"marca": "v1"`, `motor/deck-v1.css`).
- Consola: paleta del manual, Manrope, botones Brasa con texto en tinta (antes blanco), enlaces y chips en azul.
- Skills: crear-post, becoach-marketing (sin Cormorant/Montserrat/arena), motion-graficos, resumen-youtube.

Pendiente (decisión de Gio): landings de becoach_web, `slides/` y `becoach_alignyourself` siguen con identidades
anteriores; la home de becoach.pro usa Brasa en el titular y en dos botones a la vez (el manual pide un solo foco).

## 2 · 2026-11-26
Paleta azul, logo en azul, estilo Mac limpio y aplicaciones.

## 1 · 2026-11-02
Sistema de cristal en tierra y café, con Brasa.
