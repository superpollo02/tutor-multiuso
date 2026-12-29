# Manual de Uso: Presentaciones Académicas Narradas (HTML5 Offline)

Este manual explica cómo utilizar, navegar y mantener las presentaciones académicas HTML5 `1920×1080` (16:9) generadas en este proyecto. Todas las presentaciones son **autocontenidas (Zero-CDN)** y funcionan sin conexión a Internet, con la narración de voz embebida en Base64.

---

## 1. Presentaciones disponibles en el proyecto

1. **Principios Andragógicos, Carga Cognitiva y Estructura Tripartita:** `presentacion-andragogia-narrada.html` (`1.50 MB` · Paleta *Gris niebla*).
2. **Maquetación Técnica en Moodle (Paso a Paso):** `presentacion-maquetacion-moodle-narrada.html` (`1.68 MB` · Paleta *Gris niebla* + esquemas de interfaz Moodle).
3. **Teoría de la Carga Cognitiva en el Diseño Instruccional Online:** `presentacion-carga-cognitiva-narrada.html` (`1.16 MB` · Paleta *Gris niebla*).
4. **Predictibilidad Ambiental y Mitigación de la Deserción:** `presentacion-predictibilidad-desercion-narrada.html` (`1.02 MB` · Paleta *Azul noche profundo* + barra lateral).
5. **Modelo de Estructura Tripartita y Criterios Técnicos en Moodle:** `presentacion-estructura-tripartita-narrada.html` (`1.13 MB` · Paleta *Oliva / Salvia claro* + pestañas horizontales).
6. **Instructivo del Maquetador HTML5:** `presentacion-instructivo-maquetador-narrada.html` (`1.08 MB` · Paleta *Azul noche profundo* · `es-AR-ElenaNeural`).
7. **Ingeniería de Prompts para la Práctica Docente:** `presentacion-ingenieria-prompts-docente-narrada.html` (`1.61 MB` · `es-AR-ElenaNeural`).
8. **Manual de Uso:** `presentacion-manual-uso-narrada.html` (`1.32 MB`).
9. **Prompts Maestros:** `presentacion-prompts-maestros-narrada.html` (`0.83 MB`).
10. **Google NotebookLM (con logos institucionales EDUC·AI):** `presentacion-notebooklm-narrada.html` (`3.97 MB`).
11. **Webinar 25-6 (desde PPTX):** `presentacion-webinar-25-6-narrada.html` (`5.28 MB`).
12. **Curaduría Didáctica con IA · Google NotebookLM (secundaria):** `presentacion-curaduria-didactica-ai-narrada.html` (`2.76 MB` · 10 diapositivas · Paleta *Gris niebla* · drilldowns + línea de tiempo + semáforo + micro-quiz + `SFX: ON/OFF` + logos **EDUC·AI**).

---

## 2. Cómo abrir y reproducir una presentación

1. Haz doble clic sobre cualquier archivo `.html` para abrirlo en tu navegador web (Chrome, Edge, Firefox o Safari), o súbelo directamente como recurso **Archivo** en Moodle.
2. El escenario `1920×1080` se escala automáticamente para mantener la proporción 16:9 en cualquier pantalla.
3. Haz clic en **▶ Narrar** en la barra inferior para iniciar la reproducción de la diapositiva actual.

### Controles y atajos de teclado

| Acción | Botón en pantalla | Atajo de teclado |
| :--- | :--- | :--- |
| Reproducir / Pausar narración | `▶ Narrar` / `⏸ Pausar` | `P` o `Espacio` |
| Diapositiva anterior | `◀ Anterior` | `←` (Flecha izquierda) |
| Diapositiva siguiente | `Siguiente ▶` | `→` (Flecha derecha) |
| Activar / ocultar subtítulos | `Subtítulos` | `S` |
| Cambiar velocidad de voz | `1.0x` (`1.15x`, `1.25x`, `0.9x`) | — |
| Auto-avance entre diapositivas | `Auto` | — |

---

## 3. Catálogo de estilos visuales disponibles (Bajo cansancio ocular)

Al solicitar nuevas presentaciones, puedes elegir cualquiera de estas paletas **sans-serif** sin dependencias externas:

- **Gris niebla (Académico sobrio):** `#F1F4F8` / `#1E293B` / acento verde salvia `#3D7A6E`.
- **Azul noche profundo (Técnico moderno):** `#141B24` / `#E6EDF5` / acento menta `#5EEAD4`.
- **Oliva / Salvia claro (Orgánico suave):** `#F3F5F0` / `#1C2B23` / acento ocre dorado `#B45309`.
- **Papel marfil cálido (Editorial diurno):** `#F7F4EC` / `#292524` / acento terracota `#9A3412` o azul pizarra `#3B6E8C`.
- **Pizarra nocturna suave (Confort nocturno):** `#1A1F26` / `#E6E8EC` / acento ámbar `#D97706`.
- **Grafito cálido oscuro (Sin luz azul):** `#1F1D1B` / `#F5F2EB` / acento coral `#F59E0B`.

### Composiciones (Layouts) soportadas
- **Grilla modular + Mockups de interfaz** (esquemas visuales de Moodle).
- **Composición asimétrica con barra lateral izquierda** (`.rail` + flujos horizontales).
- **Pestañas horizontales superiores + Watermark** (numeración grande de fondo).
- **Minimalista centrado** (tipografía de gran escala y tarjetas translúcidas).
- **Editorial 40/60** (título fijo a la izquierda y lista estructurada a la derecha).

---

## 4. Complemento: Libros interactivos de estudio (`teach-me-everything` v2)

Además de presentaciones narradas `16:9`, el proyecto incorpora **`teach-me-everything` v2** para generar libros interactivos en un único archivo HTML **100% offline (Zero-CDN nativo)**, ideales para lectura profunda en PC o celular y para la etapa **2. La Lectura** de Moodle (*Kit Aula Nueva*).

- **Fuentes y matemáticas offline por defecto:** `build.py` incrusta automáticamente las fuentes del estilo elegido (`assets/fonts/`) y KaTeX (`assets/katex/`, solo cuando el libro incluye fórmulas), sin necesitar el flag `--offline`. Tamaño típico: `~0.6–1.5 MB`.
- **8 estilos visuales disponibles** (cambiables luego desde *Ajustes*): `modern` (recomendado), `notebook`, `library`, `high-contrast`, `chalkboard`, `newspaper`, `field-guide` y `poster`.
- **4 herramientas de lectura integradas:** búsqueda en todo el libro (`search`), lectura en voz alta (`listen`), respaldo de progreso (`backup`) y atajos de teclado (`shortcuts`).
- **Dos modos de generación:**
  - **Estudio completo:** incluye `quizzes`, `flashcards`, `test` (si es examen/curso con evaluación) y las 4 herramientas de lectura.
  - **Lectura pura Kit Aula Nueva:** `quizzes: false`, `flashcards: false`, `test: false` y `citations: true` (toda evaluación pasa a **3. La Práctica**).
- **Evaluador de fórmulas seguro:** los widgets `calc` y `plot` usan un parser propio (no JavaScript libre). Para lógica con arreglos/indexación `[...]`, usar un widget custom en `widgets/*.js`.
- **Verificación automática:** compilar con `scripts/build.py` (`0` errores) y validar con `scripts/check_book.py` (opcional si Playwright está instalado).
