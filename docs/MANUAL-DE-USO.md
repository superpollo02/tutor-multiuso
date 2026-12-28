# Manual de Uso e Instructivo Operativo (`tutor-multiuso`)

> Guía unificada para usuarios y agentes sobre cómo crear **presentaciones HTML5 narradas (16:9 Zero-CDN)** y **libros interactivos** en este repositorio.

---

## Parte 1: Para Usuarios (Flujo Guiado y Accesible)

No necesitás conocimientos de programación ni usar la terminal. El agente local del proyecto ([`tutor-maquetador.md`](../.agents/agents/tutor-maquetador.md)) sigue la regla [`flujo-accesible.md`](../.agents/rules/flujo-accesible.md) y te guía paso a paso:

1. **Elegí qué querés hacer:**
   - **Crear o actualizar una presentación con voz narrada** (para abrir en el navegador o subir a Moodle).
   - **Diseñar o revisar un módulo educativo** (estructurado en Clase, Lectura y Práctica con *Kit Aula Nueva*).
   - **Crear un libro interactivo** (estilo *Teach Me Everything*, con niveles Simple, Detallado y ELI5).
2. **Respondé las 10 preguntas guiadas (una a la vez, con opción recomendada):**
   - Tipo y densidad (narrada/orador vs. lectura).
   - Público y tono.
   - Extensión (5–6, 8–10 o 12+ diapositivas).
   - Voz narradora, idioma y ritmo (`es-AR-ElenaNeural`, `es-AR-TomasNeural` o `es-MX-DaliaNeural`; `0.9x` / `1.0x` / `1.15x`).
   - Estilo gráfico (6 opciones con **vista previa visual real obligatoria** antes de elegir).
   - Animaciones (revelado progresivo para reducir fatiga visual, dinámicas o estática).
   - Recursos gráficos y **drilldown clicable**.
   - Subtítulos, interactividad y sonidos.
   - Cierre interactivo (**micro-quiz / autoevaluación** o cierre informativo).
   - Identidad (logo/colores) y destino (HTML único, PDF o SCORM 1.2).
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
- **Skills locales:** `.agents/skills/narrated-html-slides/SKILL.md` y `.agents/skills/kit-aula-nueva/SKILL.md`.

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
- **Libros interactivos (`libros/hebreo-vol1/`):**
  ```powershell
  python libros/hebreo-vol1/gen.py
  ```

### 3. Reglas del entorno (Windows PowerShell 5.1)
- No usar `&&` ni `||`; encadenar con `;` y verificar `$LASTEXITCODE` o `$?`.
- Usar `npm.cmd` si `npm.ps1` está bloqueado.
- **Zero-CDN obligatorio:** no enlazar fuentes, estilos o scripts externos en archivos destinados a uso offline o Moodle/SCORM.
- **Caché de audio:** guardar los MP3 sintetizados en `build/audio_cache/<proyecto>/` y embeberlos como `data:audio/mpeg;base64,`.
