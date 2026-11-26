# Migración desde la versión 1 (tierra y cafés)

Así pasa cada color viejo a la paleta nueva. Brasa no cambia.

| Versión 1 | Hex viejo | Versión 2 | Hex nuevo |
|---|---|---|---|
| Brasa | `#FF5A1F` | Brasa (igual) | `#FF5A1F` |
| Brasa profunda | `#C43A08` | Brasa profunda (igual) | `#C43A08` |
| Tostado (acento sobre oscuro) | `#C9AC91` | Azul hielo | `#A9BEE0` |
| Café (íconos sobre claro) | `#7A5C4A` | Azul acero | `#3D5A8C` |
| Mineral (luz de los fondos) | `#3E4A4F` | Azul luz | `#3A5A9A` |
| Carbón (fondo oscuro) | `#1E1C1B` → `#0E0D0C` | Azul → azul noche | `#1E2A4E` → `#0A0F1F` |
| Arena (fondo claro) | `#F2EDE6` → `#E2D9CD` | Nube → nube baja | `#F5F7FA` → `#E8EDF4` |
| Niebla | `#EEF1F2` → `#D9DFE2` | Niebla azulada | `#EEF3FA` → `#D6DFEC` |
| Texto sobre claro | `#1A1918` | Tinta | `#141B2D` |
| Texto secundario sobre claro | `#5E554D` | Tinta suave | `#4E5A70` |
| Texto sobre oscuro | `#F7F5F1` | Nube | `#F5F7FA` |
| Borde de tabla | `#D6CEC3` | Línea | `#D7DEE8` |

## Qué cambiar en el kit de presentación

1. En `kit-presentacion.html`, reemplaza el bloque `/* ===== Sistema de cristal ===== */` por el contenido de `components/bundle.css` de este sistema. Antes de eso, agrega las variables de color (las de `tokens.css` de este sistema) en un `:root { … }`.
2. Cambia los colores escritos a mano en las plantillas: `#C9AC91` → `#A9BEE0`, `#7A5C4A` → `#3D5A8C`, `#1A1918` → `#141B2D`, `#5E554D` → `#4E5A70` y `#F7F5F1` → `#F5F7FA`. Haz lo mismo con los rgba equivalentes (`rgba(122,92,74,…)` → `rgba(61,90,140,…)` y `rgba(201,172,145,…)` → `rgba(169,190,224,…)`).
3. El fondo de la página del motor (`html, body { background: #0E0D0C }`) pasa a `#0A0F1F`.
4. Actualiza `02-diseno.md` con esta paleta, de modo que las próximas clases salgan en azul.

5. Los degradados de tres tonos del kit viejo pasan a dos tonos de la misma familia (ver «Degradados» en el manual), y el resplandor Brasa sale de los fondos: queda solo como `halo` detrás del foco.

Las clases ya dictadas (001 a 006) conservan su estilo tierra.
