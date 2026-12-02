# Cambios del manual de marca

## 2.5 · 2026-12-02

Gio, sobre la hoja de estilo: el sistema no se puede limitar a unos gráficos específicos. Con unos 15 reels por clase y los
videos que graba aparte, los gráficos, las animaciones, las tablas y las tarjetas dependen del mensaje y del guion; la marca
es la base.

- **Los gráficos salen del guion, no de un menú:** cada plano se compone con piezas o con diseño propio sobre las clases de la marca.
- **Revisión de diseño de cada plano** (retícula, zonas libres, tamaño mínimo, contraste, solapes, cara libre, cantidad de texto).
- **Variedad en la tanda:** ninguna composición más de tres veces.

Aplicado ese día en:
- clases-a-contenido: estilo `libre` con `scripts/piezas.py` y `estilos/piezas.css`, `scripts/revisar_plan.py` (hoja por reel
  e informe antes del render), revisor de diseño y aviso de frases que no aparecen en el render, regla de variedad y
  transcripción automática de videos sueltos en `preparar_clase.py`.
- `becoach-platform/packages/cristal`: `marco.md`, `movimiento.md` y `movimiento.js` (llenar, contar, teclear, apagar, latir,
  aguja y `dice:frase#k`), y sus copias.
- Hoja de estilo de video en Claude Design: cuadros 38 a 53 con ejemplos de piezas.

## 2.4.1 · 2026-12-02

Ajustes de Gio sobre el primer reel renderizado con el motor (que volvió a verse de principiante):

- **Siempre movimiento:** algo nuevo entra o cambia al menos cada 2 s; Gio hablando a cámara cuenta como movimiento.
- **La cámara no va siempre:** se alternan planos de cámara, solo gráfico y solo texto.
- **Plan de planos sin artefacto en producción** (unos 15 reels por clase): el storyboard visual queda para estilos nuevos y pruebas.
- **Un solo diseño:** el storyboard, la hoja de estilo de video y el reel renderizado se ven igual.

Aplicado ese día en:
- clases-a-contenido: plantilla única `estilos/v2.html` con `estilos/v2.css` y `scripts/v2.py` (titular, tabla, chat y órbita,
  con y sin cámara), reels de varios planos (`planos` en `clips.json`, `limpiar_clips.py render`) y aviso en el render si hay
  más de 2 s sin movimiento nuevo.
- `becoach-platform/packages/cristal/marco.md` y su copia.
- Hoja de estilo de video en Claude Design: los reels rehechos con el diseño v2.

## 2.4 · 2026-12-02

Reels y video vertical, sistema v2 (editado en Claude Design e importado aquí). Gio lo aprobó sobre el storyboard del reel
«Tu equipo es tu reflejo»: https://claude.ai/artifact/U6iLzqU2kjUQe2w36TEWP3

- **Retícula vertical:** márgenes de 96 px, 6 columnas de 128 + 24, alineación al borde izquierdo o al eje central.
- **Escala tipográfica `reel-*`** (tokens nuevos en el grupo «Reels y video vertical»): display 164, titular 112, apoyo 64,
  cuerpo 40, interfaz 34, meta 26 y subtítulos 54.
- **Ritmo de luz:** máximo dos planos seguidos con el mismo fondo y 6 s de azul sin un cambio (cámara, claro o panel blanco).
  Sobre azul, los paneles de interfaz van en blanco: nunca azul sobre azul.
- **Componentes de interfaz reales** (tabla comparativa, chat, órbita), grano y viñeta, transiciones por empuje, barrido o zoom.
- **Sin nombre ni marca por defecto** en los reels (decisión de Gio).
- **Storyboard antes de animar:** guion → style frames → storyboard aprobado → animación → render.
- `sombra-oscuro` corregida en Claude Design a `rgba(5,8,18,0.55)` (pendiente desde la 2.3); aquí ya estaba bien.

Aplicado ese día en:
- `becoach-platform/packages/cristal` (`marco.md`, `movimiento.md`, `movimiento.js`, `cristal.css`) y su copia en
  clases-a-contenido (`sincronizar.py`).
- clases-a-contenido: paso de storyboard en la skill y plantillas nuevas `tabla`, `chat` y `orbita`.
- Hoja de estilo de video en Claude Design: cuadros del sistema v2.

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
