# Tutor Multiuso

Repositorio de recursos instruccionales, presentaciones interactivas y libros de estudio autónomos en HTML sin dependencias de servidor.

> También disponible en formato Word: [`README.docx`](./README.docx).

## Contenido del repositorio

| Ruta | Descripción |
| --- | --- |
| `presentacion-estructura-tripartita-aula.html` | **Versión Aula (autoexplicable, sin guión):** 12 diapositivas interactivas 16:9 (`1920×1080`, 100% Zero-CDN / offline) con 23 fichas de drilldown, seguimiento de lectura, simuladores y trivia final aleatoria. |
| `presentacion-estructura-tripartita-video.html` | **Versión Video (con guión):** misma experiencia interactiva de 12 diapositivas con panel de guión (`G`), duración estimada por slide (`~7:40 min` total), modo captura limpia (`H`) y checklist pre-grabación. |
| `presentacion-estructura-tripartita-narrada.html` | **Versión Narrada (voz en off):** basada en la versión Video, con 12 audios MP3 (`es-AR-TomasNeural`, `edge-tts`) embebidos en Base64, reproductor sincronizado (`P`), velocidad (`0.9x`–`1.25x`) y auto-avance. |
| `presentacion-estructura-tripartita.html` | Versión inicial (10 diapositivas) conservada como referencia. |
| `presentacion-instructivo-maquetador-narrada.html` | **Instructivo de uso del Maquetador HTML5:** 9 diapositivas (`1920×1080`, Zero-CDN) en paleta *Azul noche profundo* con narración neuronal (`es-AR-ElenaNeural`, Base64), subtítulos (`S`), fichas desplegables, mini-trivia y animaciones CSS accesibles. |
| `presentacion-ingenieria-prompts-docente-narrada.html` | **Ingeniería de Prompts para la Práctica Docente:** 12 diapositivas (`1920×1080`, Zero-CDN) con narración neuronal (`es-AR-ElenaNeural`, Base64), subtítulos (`S`), guión (`G`), control de velocidad y auto-avance. |
| `presentacion-curaduria-didactica-ai-narrada.html` | **Curaduría Didáctica con IA · Google NotebookLM (nivel secundario):** 10 diapositivas (`1920×1080`, Zero-CDN, `2.76 MB`), paleta *Gris niebla*, animaciones dinámicas con `prefers-reduced-motion`, drilldowns clicables, línea de tiempo de 4 pasadas, semáforo de formatos, subtítulos (`S`), guión (`G`), índice (`M`), **`SFX: ON/OFF`**, micro-quiz final y logos **EDUC·AI** embebidos en Base64. |
| `build/build_curaduria_didactica_narrada.py` | Generador en Python (`edge-tts`, `es-AR-ElenaNeural`, caché en `build/audio_cache/curaduria_didactica_ai/`) para la presentación de Curaduría Didáctica con IA. |
| `build/build_prompts_docente_narrada.py` | Generador en Python (`edge-tts` + caché en `build/audio_cache/prompts_docente/`) para la presentación de Ingeniería de Prompts Docente. |
| `.agents/` | **Configuración local del proyecto (sincronizada con global `~/.gemini/config/skills/`):** agente guiado [`tutor-maquetador.md`](./.agents/agents/tutor-maquetador.md) (4 objetivos, Q8 opción 5 *Completo + SFX táctiles*, puntero al logo **EDUC·AI**), regla [`flujo-accesible.md`](./.agents/rules/flujo-accesible.md) y skills locales (`narrated-html-slides`, `kit-aula-nueva`, `offline-html-qa`). |
| `build/build-presentations.js` | Generador único en Node.js que produce ambas versiones (`-aula.html` y `-video.html`) sincronizadas. |
| `build/generate_narration.py` | Sintetiza los 12 audios MP3 con `edge-tts` (`es-AR-TomasNeural`) y genera `build/narration_b64.json`. |
| `build/build-narrated.js` | Genera `presentacion-estructura-tripartita-narrada.html` a partir de `-video.html` y `narration_b64.json`. |
| `docs/fuente-estructura-tripartita.md` | Copia textual de referencia del documento fuente de la Estructura Tripartita del Aula Virtual. |
| `guion-estructura-tripartita.md` | Guión completo slide por slide en Markdown para lectura, narración o impresión. |
| `docs/MANUAL-DE-USO.md` | Guía rápida en español sobre el flujo guiado (presentaciones narradas, Kit Aula Nueva y libros interactivos *Teach Me Everything* v2 con 8 estilos, 4 herramientas de lectura y modo offline nativo). |
| `libros/hebreo-vol1/` | Libro interactivo **Hebreo desde cero · Volumen 1** (capítulos 1 a 10). Incluye `index.html`, `book.json`, `topics/*.json`, `gen.py` y `widgets/hebreo.js`. |
| `kit-aula-nueva.zip` | Paquete empaquetado de la skill `kit-aula-nueva` (`SKILL.md`, `references/agents.yaml`, `references/tasks.yaml`). |
| `teach-me-everything/` | Copia local de la skill **`teach-me-everything` v2** sincronizada con la instalación global (89 fuentes `.woff2` y KaTeX offline nativo, 8 estilos visuales, 4 herramientas de lectura, `check_book.py` y perfiles locales `manual-usuario.md` y `kit-aula-nueva-profile.md`). |
| `README.docx` | Versión en documento Word de esta documentación. |

## Cómo usar cada componente

### 1. Presentaciones interactivas: Estructura Tripartita del Aula Virtual
Ambas versiones son **100% offline (Zero-CDN)**, mantienen relación de aspecto fija `1920×1080` e incluyen drilldowns internos, animaciones y simuladores en vivo:

- **Para publicar en Moodle / uso autónomo:** abrí `presentacion-estructura-tripartita-aula.html`.
- **Para grabar en video con locución:** abrí `presentacion-estructura-tripartita-video.html`.
- **Atajos de teclado:**
  - `←` / `→`, `Espacio`, `Re Pág` / `Av Pág`: cambiar de diapositiva.
  - `M`: abrir/cerrar índice visual rápido.
  - `Esc`: cerrar ficha de drilldown o índice.
  - `G` *(solo versión Video)*: mostrar u ocultar el panel de guión.
  - `H` *(solo versión Video)*: modo pantalla limpia (oculta la barra inferior para grabar).
- **Qué incluyen los simuladores:**
  - *Órbita SVG animada* (Slide 1), *distribución ilustrativa de hitos* (Slide 3), *flujo paso a paso SVG* (Slide 4), *escala temporal y demo de ventana nueva* (Slide 5), *comparador de formatos de lectura* (Slide 6), *mini-juego Conectar Bloques + Multiple Choice* (Slide 7), *simulador anti-trampa con orden al azar y depuración de `P1`* (Slide 8), *comparador de formatos Moodle* (Slide 9), *simulador de candado 60%/70%* (Slide 10) y *checklist operativo filtrable guardado en `localStorage`* (Slide 11).
- **Regenerar ambas versiones desde la fuente única:**
  ```bash
  node build/build-presentations.js
  ```
- **Impresión / PDF:** `Ctrl+P` / `Cmd+P` acomoda una diapositiva `1920×1080` por página ocultando controles y guión.

### 2. Libros interactivos de estudio (`teach-me-everything` v2)
- **Motor actualizado a v2 (100% offline / Zero-CDN nativo):** `build.py` embebe automáticamente las fuentes del estilo elegido (`assets/fonts/`) y KaTeX (`assets/katex/`, solo si el libro tiene fórmulas) sin necesidad de pasar `--offline <katex-dist>`. Para un archivo liviano con CDN se usa `"offline": false`.
- **8 estilos visuales disponibles:** `modern` (por defecto), `notebook`, `library`, `high-contrast`, `chalkboard`, `newspaper`, `field-guide` y `poster`.
- **4 herramientas de lectura nuevas:** búsqueda en todo el libro (`search`), lectura en voz alta (`listen`), respaldo de progreso (`backup`) y atajos de teclado (`shortcuts`).
- **Dos perfiles de uso:**
  - *Estudio completo*: incluye `quizzes`, `flashcards` y `test` (según propósito).
  - *Lectura pura Kit Aula Nueva* (`references/kit-aula-nueva-profile.md`): `quizzes: false`, `flashcards: false`, `test: false`, `citations: true` para subir como recurso **Archivo** en **2. La Lectura** de Moodle.
- **Compilación y QA (opcional con Playwright):**
  ```powershell
  python teach-me-everything/teach-me-everything/scripts/build.py libros/<nombre> -o libros/<nombre>/index.html
  python teach-me-everything/teach-me-everything/scripts/check_book.py libros/<nombre>/index.html
  ```
- **Libro de ejemplo incluido (`libros/hebreo-vol1/`):**
  - **Lectura directa:** abrí `libros/hebreo-vol1/index.html` en la PC o en el celular.
  - **Nota de compatibilidad v1 → v2:** `libros/hebreo-vol1/index.html` se conserva compilado con v1. Si se recompila con v2, conviene pasar la expresión de arreglo (`['אֶפֶס',...][n]`) del capítulo `#t-infinitivo` a un widget en `widgets/hebreo.js` (el nuevo evaluador seguro de fórmulas de v2 no admite indexación `[...]`) y quitar los `*` del título `"El infinitivo, *¿cuál?*"`.

### 3. Manual de uso unificado, Kit Aula Nueva y auditoría automática
- Consultá [`docs/MANUAL-DE-USO.md`](./docs/MANUAL-DE-USO.md) para ver la guía completa actualizada (flujo guiado para usuarios, instructivo operativo del agente local `.agents/`, generación de presentaciones narradas y libros interactivos).
- El archivo `kit-aula-nueva.zip` contiene la definición de la metodología (`SKILL.md`) junto con la configuración de agentes y tareas (`references/agents.yaml` y `references/tasks.yaml`).
- **Automatización semanal activa:** `Auditoría semanal Tutor Multiuso (Skills y QA)` (`tutor-multiuso-skills-qa`) se ejecuta todos los lunes a las `09:00` (`America/Argentina/Buenos_Aires`) para comprobar la paridad SHA-256 de skills (global vs. proyecto) y correr `offline-html-qa` sobre todas las presentaciones narradas.

## Nota sobre `teach-me-everything/`
La carpeta `teach-me-everything/` está registrada en Git como repositorio embebido (`gitlink`, modo `160000`) apuntando originalmente a [`atharva557/teach-me-everything`](https://github.com/atharva557/teach-me-everything.git). Localmente su contenido interno (`teach-me-everything/teach-me-everything/`) fue sincronizado con la versión **v2** y las personalizaciones del proyecto (`manual-usuario.md`, `kit-aula-nueva-profile.md`, fuentes `.woff2` y KaTeX offline), manteniendo la misma paridad que la instalación global en `~/.gemini/config/skills/teach-me-everything/`.

## Repositorio remoto
- **GitHub:** https://github.com/superpollo02/tutor-multiuso.git
- **Rama principal:** `main`
