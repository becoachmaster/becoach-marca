# Redes

Piezas para Instagram, Facebook, LinkedIn, TikTok y YouTube.

- **Post (1080 × 1080) y carrusel (1080 × 1350):** fondo `fondo` o `fondo-claro`, una frase corta con una sola palabra en Brasa (`brillo` sobre azul, Brasa profunda sobre claro) y el logotipo abajo a la izquierda, a un 25 % del ancho.
- **Historia y reel (1080 × 1920):** deja libres 250 px arriba y 340 px abajo para la interfaz de la app: ahí solo va video o fondo, nunca texto, tarjetas ni la diapositiva. El botón de acción va en Brasa.
- **Reels de clase y videos:** la Brasa puede aparecer varias veces (la píldora que sigue la palabra del subtítulo, la palabra clave, el aro de la cámara, el foco de una tarjeta), pero sin exagerar: si todo brilla, nada es foco. La píldora del subtítulo va en Brasa con el texto en blanco a 24 px o más. Sobre fondo claro, la Brasa como texto va en Brasa profunda.
- **La diapositiva nunca va sola en un video:** se intercala con la cámara de Gio, o va junto a ella, para que el video tenga movimiento y no quede en puro texto e imágenes fijas.
- **Miniatura de YouTube (1280 × 720):** 4 a 6 palabras en nube, una etiqueta `brasa` y el isotipo blanco en una esquina.
- **Avatar:** isotipo azul sobre blanco.

Una sola idea por pieza. Si hay foto (siempre de Gio), va con una capa azul encima, del 40 % al 70 %, para que el texto se lea.

## Reels y video vertical · sistema v2

Vigente desde el 2026-12-02. Gio lo aprobó sobre el storyboard del reel «Tu equipo es tu reflejo» (https://claude.ai/artifact/U6iLzqU2kjUQe2w36TEWP3). Aplica a reels, historias en video, cortes de clase y gráficos de video verticales (1080 × 1920).

- **Retícula:** 96 px de margen a cada lado (888 de ancho útil) y 6 columnas de 128 px con 24 de medianil. Todo se alinea al borde izquierdo (x = 96) o al eje central (x = 540), en múltiplos de 8. Los textos y las tarjetas van entre y = 250 e y = 1580.
- **Escala tipográfica de reels** (estilos `reel-*`): display de 164 px, titular de 112, frase de apoyo de 64, cuerpo de 40, interfaz de 34, meta de 26 y subtítulos de 54. Se usa una sola fuente: el contraste sale del tamaño, el peso y el interlineado (0,92 en display, con tracking negativo solo en tamaños grandes).
- **Ritmo de luz:** nunca van más de dos planos seguidos con el mismo fondo, ni más de 6 s de azul sin un cambio. La cámara, el fondo claro (nube) o un panel blanco rompen la serie. El oscuro acompaña el problema y la tensión; el claro, el giro y la salida.
- **Paneles claros sobre azul:** sobre fondo azul, los paneles de interfaz (tablas, chats, listas) van en blanco al estilo Mac, con borde `linea` y sombra larga. Nunca van azul sobre azul.
- **Componentes de interfaz reales**, no tarjetas de plantilla: una tabla comparativa con encabezado y filas de 1 px; un chat con avatares de iniciales, hora y doble check; una órbita de nodos para «lo que haces vuelve a ti», y baldosas con íconos de trazo fino. Los nombres de las personas son inventados y genéricos.
- **Profundidad:** el fondo oscuro lleva luz de azul luz, una viñeta suave y grano fino (6 %), sin formas decorativas.
- **Movimiento:** las palabras entran cuando Gio las dice, con máscara o desenfoque (expo.out, 0,6 s), y salen rápido. Cada plano lleva un acercamiento lento (3 %). Las transiciones son por empuje, barrido de luz o zoom a través, nunca con un fundido simple entre planos. El detalle técnico está en el sistema de cristal (`marco.md` y `movimiento.md`).
- **Siempre movimiento:** algo nuevo entra o cambia al menos cada 2 s. Gio hablando a cámara cuenta como movimiento.
- **La cámara no va siempre:** se alternan planos de cámara, de solo gráfico y de solo texto.
- **Planos con cámara:** hay tres planos base. Cámara completa para el gancho y las frases fuertes, pantalla dividida (cámara arriba, gráfico abajo) y gráfico con la cámara en una tarjeta de 300 × 400 con aro Brasa. Se cambia de plano cada 3 a 6 s, en los golpes de la voz.
- **Sin nombre ni marca por defecto:** el nombre público (Gio Moreno) y el logo de BeCoach no van en los reels, porque la cuenta ya los muestra. Se agregan solo si Gio lo pide para una pieza.
- **Proceso:** guion y transcripción con tiempos y luego el plan de planos. Para estilos nuevos o pruebas, se hacen además 3 o 4 style frames y un storyboard visual que Gio aprueba. En producción (unos 15 reels por clase), el plan va como datos del clip, sin artefacto, para no gastar tokens. Nada se anima sin plan.
- **Un solo diseño:** el storyboard, la hoja de estilo de video y el reel renderizado deben verse igual. Las medidas viven en el sistema de cristal y en las plantillas v2 de clases-a-contenido.
- **Los gráficos salen del guion, no de un menú:** la marca es fija (retícula, escala, paleta, paneles blancos sobre azul, ritmo de luz, movimiento); lo que se ve en cada plano se diseña para lo que Gio dice en ese momento. Una cifra se vuelve un contador, una reunión cancelada un calendario tachado, lo que alguien escribe un mensaje que se teclea, un juicio frente a un hecho una comparación. Los reels se componen con **piezas** (contador, barras, dona, línea, personas, lista que se tacha, comparación, cambio de idea, tarjetas, notificación, chat, correo, calendario, línea de tiempo, flujo con ciclo, medidor, cita, ícono, mensaje que se escribe) o con diseño propio sobre las mismas clases. Los estilos fijos (titular, tabla, chat, órbita) son recetas, no el límite.
- **Cada plano se revisa contra la marca:** todo dentro de la retícula y de las zonas libres, texto de 24 px o más, contraste suficiente, piezas sin encimarse, nada sobre la cara, máximo 5 piezas y unas 40 palabras en pantalla. Datos solo verificables, con la fuente en pantalla.
- **Variedad:** dos planos seguidos no repiten la misma composición, y en una tanda (unos 15 reels por clase, más los videos grabados aparte) ninguna composición aparece más de tres veces.
