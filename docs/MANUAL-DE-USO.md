# Manual de Uso e Instructivo Operativo (`tutor-multiuso`)

> Guía unificada para usuarios y agentes sobre cómo crear **presentaciones HTML5 narradas (16:9 Zero-CDN)** y **libros interactivos** en este repositorio.

---

## Parte 1: Para Usuarios (Flujo Guiado y Accesible)

No necesitás conocimientos de programación ni usar la terminal. El agente local del proyecto ([`tutor-maquetador.md`](../.agents/agents/tutor-maquetador.md)) sigue la regla [`flujo-accesible.md`](../.agents/rules/flujo-accesible.md) y te guía paso a paso:

1. **Elegí qué querés hacer:**
   - **Crear o actualizar una presentación con voz narrada** (para abrir en el navegador o subir a Moodle).
   - **Diseñar o revisar un módulo educativo** (estructurado en Clase, Lectura y Práctica con *Kit Aula Nueva*).
   - **Crear o actualizar un libro interactivo de estudio** (*Teach Me Everything* v2: HTML único **100% offline**, 3 niveles Simple/Detallado/ELI5, 8 estilos visuales y 4 herramientas de lectura).
   - **Revisar o corregir un archivo existente** del proyecto.
2. **Respondé las 10 preguntas guiadas (una a la vez, con opción recomendada):**
   - Tipo y densidad (narrada/orador vs. lectura).
   - Público y tono.
   - Extensión (5–6, 8–10 o 12+ diapositivas).
   - Voz narradora, idioma y ritmo (`es-AR-ElenaNeural`, `es-AR-TomasNeural` o `es-MX-DaliaNeural`; `0.9x` / `1.0x` / `1.15x`).
   - Estilo gráfico (6 opciones con **vista previa visual real obligatoria** antes de elegir).
   - Animaciones (revelado progresivo para reducir fatiga visual, dinámicas o estática).
   - Recursos gráficos y **drilldown clicable**.
   - Subtítulos, interactividad y sonidos (incluye **opción 5**: controles completos `S`/`G`/`M`/auto-avance/velocidad + efectos de sonido sutiles con `SFX: ON/OFF`).
   - Cierre interactivo (**micro-quiz / autoevaluación** o cierre informativo).
   - Identidad (logo/colores; el logo institucional **EDUC·AI** ya está disponible en `build/build_notebooklm_narrada.py` y `build/build_curaduria_didactica_narrada.py`) y destino (HTML único, PDF o SCORM 1.2).
2b. **Si elegiste un libro interactivo (`teach-me-everything` v2), respondé estas preguntas guiadas (una a la vez):**
   - Propósito y modo (*Estudio completo* vs. *Lectura pura Kit Aula Nueva* con `quizzes`/`flashcards`/`test` en `false` y `citations: true`).
   - Público y nivel (universitario, secundario, autodidacta o examen competitivo).
   - Estilo visual (**8 opciones**: `modern`, `notebook`, `library`, `high-contrast`, `chalkboard`, `newspaper`, `field-guide` o `poster`).
   - Herramientas de lectura (`search`, `listen`, `backup`, `shortcuts`) y modo offline (**activado por defecto** con fuentes y KaTeX embebidos; `"offline": false` solo si pedís CDN).
   - Patrón de examen (solo si aplica modo *Estudio completo* para un examen).
   - Entrega final (archivo HTML único, enlace en Antigravity o GitHub Pages con confirmación previa).
3. **Recibí el archivo listo:** el agente ejecuta todo internamente y te entrega el enlace directo para abrir con doble clic en tu navegador.

### Atajos de teclado en las presentaciones narradas
- `←` / `→` o `Espacio`: cambiar de diapositiva.
- `P`: reproducir o pausar la narración.
- `S`: mostrar u ocultar subtítulos.
- `G`: abrir o cerrar el panel de guión.
- `M`: abrir o cerrar el índice visual rápido (en presentaciones que lo incluyan).
- `Esc`: cerrar paneles abiertos.
- `Ctrl+P` / `Cmd+P`: imprimir o exportar a PDF sin barras de control.

---

## Parte 2: Para Agentes y Mantenimiento Técnico

### 1. Contexto local del proyecto (`.agents/`)
Este repositorio cuenta con configuración propia en `.agents/` (prioritaria sobre la global):
- **Agente:** [`.agents/agents/tutor-maquetador.md`](../.agents/agents/tutor-maquetador.md)
- **Regla:** [`.agents/rules/flujo-accesible.md`](../.agents/rules/flujo-accesible.md)
- **Skills locales (sincronizadas con `~/.gemini/config/skills/`):** `.agents/skills/narrated-html-slides/SKILL.md`, `.agents/skills/kit-aula-nueva/SKILL.md` y `.agents/skills/offline-html-qa/SKILL.md`.
- **Skill de libros interactivos:** `teach-me-everything` v2 (global en `~/.gemini/config/skills/teach-me-everything/` y sincronizada en `teach-me-everything/teach-me-everything/`).
- **Auditoría semanal programada:** `Auditoría semanal Tutor Multiuso (Skills y QA)` (`tutor-multiuso-skills-qa`, lunes `09:00` `America/Argentina/Buenos_Aires`), que verifica paridad SHA-256 de skills y ejecuta `offline-html-qa` sobre `presentacion-*-narrada.html`.

### 2. Regenerar presentaciones del proyecto
- **Estructura Tripartita (Aula + Video):**
  ```powershell
  node build/build-presentations.js
  ```
- **Estructura Tripartita Narrada:**
  ```powershell
  python build/generate_narration.py; if ($?) { node build/build-narrated.js }
  ```
- **Ingeniería de Prompts Docente (Narrada):**
  ```powershell
  python build/build_prompts_docente_narrada.py
  ```
- **Curaduría Didáctica con IA · Google NotebookLM (Narrada):**
  ```powershell
  python build/build_curaduria_didactica_narrada.py
  ```
- **Libros interactivos (`libros/hebreo-vol1/`):**
  ```powershell
  python libros/hebreo-vol1/gen.py
  ```

### 3. Reglas del entorno (Windows PowerShell 5.1)
- No usar `&&` ni `||`; encadenar con `;` y verificar `$LASTEXITCODE` o `$?`.
- Usar `npm.cmd` si `npm.ps1` está bloqueado.
- **Zero-CDN obligatorio:** no enlazar fuentes, estilos o scripts externos en archivos destinados a uso offline o Moodle/SCORM.
- **Caché de audio:** guardar los MP3 sintetizados en `build/audio_cache/<proyecto>/` y embeberlos como `data:audio/mpeg;base64,`.
