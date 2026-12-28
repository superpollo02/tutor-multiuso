# Instructivo de Inicio para el Agente (`tutor-multiuso`)

> **Propósito:** Guía operativa paso a paso para que cualquier agente que inicie una conversación en este repositorio sepa qué leer, cómo generar o actualizar presentaciones HTML5 (Aula, Video, Narrada) y qué errores evitar.

---

## Paso 1: Contexto rápido al iniciar la conversación
1. Leer [`README.md`](../README.md) para conocer el mapa actual del repositorio.
2. Si la tarea involucra la **Estructura Tripartita del Aula Virtual**, usar como fuente única [`docs/fuente-estructura-tripartita.md`](./fuente-estructura-tripartita.md) (no depender de unidades externas como `E:\`).
3. Si el usuario pide crear o adaptar presentaciones narradas offline, cargar la skill global **`narrated-html-slides`** (`~/.gemini/config/skills/narrated-html-slides/SKILL.md`).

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
2. Usar `edge-tts` (`es-AR-TomasNeural`) para sintetizar un MP3 por `<section>` y embeberlos en Base64.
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
1. Confirmar sintaxis JS válida en los scripts embebidos.
2. Confirmar que el número de `<section>` coincida con el número de pistas `data:audio/mpeg;base64,`.
3. Si se modificaron archivos del repo, actualizar `README.md` y subir a `origin/main` (skill `ps5-git-sync`):
   ```powershell
   git add <archivos>; if ($?) { git commit -m "tipo: descripción" }; if ($?) { git push origin main }
   ```
