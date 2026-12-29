---
name: narrated-html-slides
description: >
  Pipeline reproducible para generar presentaciones HTML5 16:9 (1920x1080) Zero-CDN
  en tres variantes sincronizadas (Aula autoexplicable, Video con guión y Narrada
  con voz en off Base64 mediante edge-tts). Usar cuando el usuario pida convertir
  una presentación con guión en una versión narrada offline o mantener variantes
  sincronizadas para Moodle/SCORM y grabación de video.
---

# Narrated HTML Slides (Zero-CDN · 3 Variantes)

Captura el flujo verificado para producir presentaciones HTML5 autocontenidas (`1920×1080`) con interactividad, drilldowns internos y narración en off embebida en Base64.

## Cuándo usar esta skill
- Cuando se necesite entregar **dos o tres variantes** desde una única fuente:
  1. **Aula (`-aula.html`):** autoexplicable, sin guión de orador, con seguimiento de fichas exploradas y trivia final.
  2. **Video (`-video.html`):** con panel de guión (`G`), duración estimada y modo captura limpia (`H`).
  3. **Narrada (`-narrada.html`):** basada en `-video.html`, con audios MP3 generados con `edge-tts` embebidos en Base64, reproductor sincronizado (`P`), velocidad (`0.9x`–`1.25x`) y auto-avance.

## Enfoques descartados (y por qué)
- **Clonación de voz con `edge-tts`:** `edge-tts` solo soporta voces neuronales de Microsoft (`es-AR-TomasNeural`, `es-AR-ElenaNeural`), no clona voces desde un `.wav`/`.mp3`. Para voz masculina rioplatense pausada usar `es-AR-TomasNeural` con `rate="+0%"`, `pitch="-2Hz"`.
- **Carpetas `audio/` externas:** rompen la portabilidad al subir un único HTML a Moodle/SCORM; embeber cada pista como `data:audio/mpeg;base64,...`.
- **CDN externos (D3.js, Google Fonts):** fallan en entornos offline o restringidos; usar SVG + JS nativo y pilas tipográficas del sistema.
- **`npm` en PowerShell 5.1:** `npm.ps1` suele estar bloqueado por ExecutionPolicy; usar `npm.cmd`.
- **`node -e` dentro de `if (...) { ... }` en PowerShell 5.1:** provoca `MissingEndCurlyBrace` al mezclar llaves y comillas escapadas; ejecutar scripts `.js` dedicados.

## Enriquecimiento no destructivo de HTML existentes
Cuando se parte de una presentación HTML externa que no debe sobrescribirse:
1. Inyectar un bloque `<style>` + `<div class="mz-dock">` + `<div class="mz-subtitles">` + `<script>` antes de `</head>` y `</body>` generando un archivo `*_narrada.html` nuevo.
2. Usar `MutationObserver` sobre los `<section>` para detectar cambios de slide activa y sincronizar el audio sin alterar el router original.
3. **Subtítulos opcionales en blanco (`[S]`):** dividir el texto por puntuación (`/(?<=[.,;:])\s+/`) y seleccionar la frase según `audio.currentTime / audio.duration`.

## Procedimiento verificado
1. **Generar audios con `edge-tts` (Python):**
   ```powershell
   python build/generate_narration.py
   ```
   Extrae `VIDEO_SCRIPTS` del HTML de video, sintetiza `slide-01.mp3`..`slide-NN.mp3` y exporta `build/narration_b64.json`.
2. **Ensamblar el HTML narrado (Node.js):**
   ```powershell
   node build/build-narrated.js
   ```
   Inyecta los data URIs Base64, el reproductor en `.deck-controls` y engancha `showSlide` para sincronizar reproducción y auto-avance.
3. **Verificación obligatoria (`offline-html-qa`):**
   - Ejecutar la skill local `.agents/skills/offline-html-qa/SKILL.md` para validar sintaxis JS, ausencia de `<script>`/`<link>` con `http(s)://`, paridad `sections === tracks` (`data:audio/mpeg;base64,`), narraciones no genéricas y peso total (advertir si supera `10 MB`).
   - Verificar que el archivo `-video.html` original permanezca intacto.

## Catálogo de Paletas de Bajo Cansancio Ocular (Sans-Serif · Zero-CDN)
Usar pilas tipográficas del sistema (`'Segoe UI', system-ui, -apple-system, sans-serif`) sin dependencias externas:
1. **Gris niebla (Académico sobrio):** fondo `#F1F4F8`, tarjetas `#F8FAFC`, texto `#1E293B`, acento `#3D7A6E` (verde salvia).
2. **Azul noche profundo (Técnico moderno):** fondo `#141B24`, tarjetas `#1E293B`, barra `#0F151D`, texto `#E6EDF5`, acento `#5EEAD4` (menta).
3. **Oliva / Salvia claro (Orgánico suave):** fondo `#F3F5F0`, tarjetas `#FAFAF7`, texto `#1C2B23`, acento `#B45309` (ocre dorado) y `#3F5E4D` (oliva).
4. **Papel marfil cálido (Editorial diurno):** fondo `#F7F4EC`, texto `#292524`, acento `#9A3412` (terracota) o `#3B6E8C` (azul pizarra).
5. **Pizarra nocturna suave (Confort nocturno):** fondo `#1A1F26`, texto `#E6E8EC`, acento `#D97706` (ámbar) o `#6BA3BE` (celeste).
6. **Grafito cálido oscuro (Sin luz azul):** fondo `#1F1D1B`, texto `#F5F2EB`, acento `#F59E0B` (coral).

## Formas de Visualización y Composición (Layouts)
- **Grilla modular + Mockups de interfaz:** tarjetas con borde izquierdo de acento y esquemas visuales de UI (ej. `.moodle-box` para secciones y subsecciones).
- **Composición asimétrica con barra lateral (`.rail`):** columna izquierda fija con número de sección, título y puntos de progreso; lienzo principal con flujos horizontales.
- **Pestañas horizontales + Watermark:** barra superior de pestañas por bloque temático, numeración grande de fondo (`watermark`) y bloques con borde superior.
- **Minimalista centrado (Glass sutil):** tipografía de gran escala, separadores sutiles y tarjetas translúcidas.
- **Editorial 40/60:** título fijo a la izquierda y lista estructurada a la derecha.

## Animaciones, Interactividad y Audio Táctil (Zero-CDN)
- **Animaciones suaves:** entrada escalonada (`staggered reveal`, `0.35s ease-out`, delay `60ms`–`90ms`), trazado SVG progresivo (`stroke-dashoffset`) y conteo numérico suave en cifras clave.
- **Interactividad en diapositiva:** *drilldowns* (fichas expandibles al clic), comparadores/pestañas locales (ej. *Antes vs. Después*), mini-trivia de cierre con retroalimentación inmediata y resaltado sincronizado con `audio.currentTime / audio.duration`.
- **Audio interactivo (Web Audio API):** síntesis procedural ligera (`AudioContext`, `gain` `0.06`–`0.12`, `40ms`–`120ms`) para *clicks* en drilldowns y *chimes* en respuestas correctas, sin MP3 externos y con botón `Mute SFX` para no competir con la narración.
- **Patrón verificado de referencia (`build/build_curaduria_didactica_narrada.py`):** paleta *Gris niebla*, animaciones dinámicas con `@media (prefers-reduced-motion: reduce)`, drilldowns clicables + línea de tiempo + semáforo de formatos + micro-quiz final, controles completos con `SFX: ON/OFF` (opción 5 de Q8 en `tutor-maquetador.md`) y reutilización directa del logo institucional **EDUC·AI** (`LOGO_BANNER_SRC` y `SOCIAL_BANNER_SRC` en `build/build_notebooklm_narrada.py`, optimizados a JPEG Base64).
- **Vista previa obligatoria de paletas:** antes de preguntar el estilo gráfico, enlazar siempre `build/style_previews.html`.

## Entrada desde `.ppt` / `.pptx` y Regla de Fidelidad
- **Extracción de fuente:**
  - `.pptx`: extraer mediante `extract-pptx.py` (`python-pptx`) y recordar el esquema exacto de `extracted-slides.json`: cada slide tiene las claves `number`, `title`, `content` (lista de textos — **no** `text`), `images` (lista de dicts con `path`, `width`, `height`) y `notes` (notas del orador).
  - `.ppt` (legacy): convertir previamente a `.pptx` con LibreOffice (`soffice --headless --convert-to pptx`).
  - **Optimización de imágenes:** si el HTML resultante con PNGs en Base64 supera `10 MB`, redimensionar/comprimir imágenes grandes (JPEG/WebP, máx. 1600 px) antes de embeberlas para mantener compatibilidad ágil con Moodle y móviles.
  - **Calidad de guión desde notas del orador (flujo en 2 pasos):**
    1. Exportar primero las notas extraídas en bruto a **`docs/notas-<nombre>.md`** para que el usuario las revise, edite y devuelva.
    2. Recién con esas notas editadas por el usuario, transformarlas en el guión limpio en primera persona **`docs/guion-<nombre>.md`** (inspeccionando imágenes de slides sin notas) y pedir aprobación antes de generar MP3. Nunca sintetizar audio directo sobre notas en bruto con acotaciones (`"El orador..."`, `"Contenido visual:"`), apuntes sueltos o slides vacías, ni leer títulos/encabezados internos de las notas (ej. `"Bienvenida a los participantes..."`, `"El Flujo de Trabajo Completo"`).
  - **Estándar de reproductor e índice:** usar los encabezados `## Slide N · <Título>` de `docs/guion-<nombre>.md` para poblar el Índice Rápido (`M`), dividir subtítulos (`S`) por oración sincronizada con `audio.currentTime / audio.duration` e incluir barra de progreso visual sobre la barra inferior.
- **Regla obligatoria de pregunta previa (SOLO cuando el usuario adjunta `.ppt` o `.pptx`):**
  Antes de generar el HTML, preguntar con `ask_question` si desea:
  1. **Transformación 100% fiel:** convertir a HTML interactivo respetando el **100% del contenido**, sin modificar la secuencia, la cantidad ni el texto de las slides.
  2. **Con modificaciones:** permitir cambios en la secuencia, en la cantidad de slides y/o en el texto (indicando en cuáles o en todos).
- **Invariantes de `frontend-slides`:** escenario fijo `1920×1080` escalado uniformemente (sin reflow en móviles), visibilidad controlada por `.active` (`visibility`, `opacity`, `pointer-events`) y soporte `prefers-reduced-motion`.
