# Instructivo de Inicio para el Agente (`tutor-multiuso`)

> **Propósito:** Guía operativa paso a paso para que cualquier agente que inicie una conversación en este repositorio sepa qué leer, cómo generar o actualizar presentaciones HTML5 (Aula, Video, Narrada) y qué errores evitar.

---

## Paso 1: Contexto rápido al iniciar la conversación
1. Leer [`README.md`](../README.md) y el agente local [`.agents/agents/tutor-maquetador.md`](../.agents/agents/tutor-maquetador.md) (regla [`flujo-accesible.md`](../.agents/rules/flujo-accesible.md)).
2. Si la tarea involucra la **Estructura Tripartita del Aula Virtual**, usar como fuente única [`docs/fuente-estructura-tripartita.md`](./fuente-estructura-tripartita.md) (no depender de unidades externas como `E:\`).
3. Cargar la skill local correspondiente (`.agents/skills/` tiene prioridad sobre global):
   - **Presentaciones narradas 16:9:** `.agents/skills/narrated-html-slides/SKILL.md` (mostrar `build/style_previews.html` antes de preguntar estilo; Q8 incluye opción 5 *Completo + SFX táctiles*; logo **EDUC·AI** ya referenciado en `build/build_notebooklm_narrada.py` y `build/build_curaduria_didactica_narrada.py`).
   - **Aulas virtuales Moodle:** `.agents/skills/kit-aula-nueva/SKILL.md`.
   - **Control de calidad HTML5:** `.agents/skills/offline-html-qa/SKILL.md`.
   - **Libros interactivos (`teach-me-everything` v2):** `~/.gemini/config/skills/teach-me-everything/` (sincronizado en `teach-me-everything/teach-me-everything/`). **Reglas v2:** offline/Zero-CDN nativo por defecto (no usar `--offline <katex-dist>`), 8 estilos visuales, 4 herramientas de lectura (`search`, `listen`, `backup`, `shortcuts`), y parser seguro de fórmulas (no admite indexación `[...]` en `calc`/`plot`; mover esa lógica a `widgets/*.js`).
   - **Actualización de `teach-me-everything`:** nunca sobrescribir a ciegas la copia global v1/v2 porque perdería `references/manual-usuario.md`, `references/kit-aula-nueva-profile.md`, Paso 0 en `SKILL.md`, menciones a *Antigravity* y la nota de PDFs `>50` págs. en `intake.md`.

---

## Paso 2: Regenerar las presentaciones del proyecto
El proyecto mantiene **tres versiones sincronizadas** sin sobrescribir el original de referencia:

1. **Regenerar versión Aula (autoexplicable, sin guión) y versión Video (con guión):**
   ```powershell
   node build/build-presentations.js
   ```
   Genera:
   - `presentacion-estructura-tripartita-aula.html`
   - `presentacion-estructura-tripartita-video.html`

2. **Generar audios de voz en off (`edge-tts`) y versión Narrada:**
   ```powershell
   python build/generate_narration.py
   node build/build-narrated.js
   ```
   - Usa la voz masculina rioplatense **`es-AR-TomasNeural`** (`rate="+0%"`, `pitch="-2Hz"`) o **`es-AR-ElenaNeural`** (ej. en `presentacion-instructivo-maquetador-narrada.html`).
   - Embebe las pistas MP3 en **Base64** dentro del HTML narrado (100% Zero-CDN / offline).

---

## Paso 3: Enriquecer una presentación HTML externa (modo no destructivo)
Cuando el usuario entregue un HTML ya existente (ej. tableros o informes) para agregarle animaciones, interactividad, voz en off y subtítulos:
1. **Nunca sobrescribir el archivo original**; generar siempre `*_narrada.html`.
2. Usar `edge-tts` (`es-AR-ElenaNeural` por defecto, o `es-AR-TomasNeural` si se solicita voz masculina) para sintetizar un MP3 por `<section>` y embeberlos en Base64.
3. Inyectar antes de `</head>` y `</body>`:
   - Animaciones CSS de entrada respetando `@media (prefers-reduced-motion: reduce)`.
   - Reproductor en barra inferior: `▶ Narrar [P]`, barra de progreso, velocidad (`0.9x`–`1.25x`), `Auto ✓`, `Subtítulos [S]` (texto blanco sincronizado por frase) y `Guión [G]`.
   - `MutationObserver` sobre los `<section>` para detectar cambios de slide y sincronizar el audio sin alterar el router original.

---

## Paso 4: Reglas del entorno (Windows PowerShell 5.1)
- **No usar `&&` ni `||`:** encadenar comandos con `;` y verificar `$LASTEXITCODE`.
- **No usar `npm` directo:** `npm.ps1` suele estar bloqueado; ejecutar **`npm.cmd`**.
- **No usar `node -e "..."` dentro de `if (...) { ... }`:** provoca errores de llaves; usar scripts `.js` dedicados.
- **No usar CDN externos** (`d3.js`, Google Fonts) en presentaciones destinadas a Moodle/SCORM offline.

---

## Paso 5: Verificación antes de entregar o subir a GitHub
1. Ejecutar el control obligatorio **`offline-html-qa`** (`.agents/skills/offline-html-qa/SKILL.md`): `http_refs == 0`, `img == data_img`, paridad `<section> == data:audio/mpeg;base64,`, sintaxis JS limpia (`node --check`) y peso `< 10 MB` (o advertencia explícita).
2. Si se modificaron libros interactivos (`teach-me-everything` v2), ejecutar `scripts/build.py` (0 errores) y `scripts/check_book.py` (opcional si Playwright está instalado).
3. Si se modificaron archivos del repo, actualizar `README.md` y subir a `origin/main`:
   ```powershell
   git add <archivos>; if ($?) { git commit -m "tipo: descripción" }; if ($?) { git push origin main }
   ```
