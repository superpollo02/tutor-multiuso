# Guía del Tutor Multiuso: Presentaciones HTML5 Dinámicas y Narradas

Esta guía explica cómo utilizar el **Tutor Multiuso** para transformar documentos, apuntes o presentaciones tradicionales en **presentaciones HTML5 dinámicas, interactivas y narradas offline**, y detalla por qué este formato supera a las diapositivas estáticas (PowerPoint y Google Slides).

---

## 1. Cómo usar el Tutor Multiuso para crear presentaciones HTML

El flujo de trabajo está diseñado para pasar de una fuente cruda a un único archivo `.html` autocontenido (`Zero-CDN`) listo para abrir en cualquier navegador o subir a Moodle.

### Paso 1: Entregar la fuente
Puedes iniciar el proceso adjuntando o pegando cualquiera de estas fuentes:
- **Documentos de texto o Markdown** (`.txt`, `.md`, marco teórico, guiones o apuntes).
- **Presentaciones existentes** (`.ppt` o `.pptx`).

> **Regla especial para `.ppt` / `.pptx`:** Si adjuntas un archivo de presentación, el Tutor Multiuso te preguntará primero si deseas una **transformación 100% fiel** (respetando exactamente la secuencia, cantidad y texto original de las diapositivas) o si autorizas **modificaciones** en la estructura o redacción.

### Paso 2: Definir estilo y audiencia (opcional con `/grill-me`)
Si buscas un acabado personalizado, puedes pedir que te entreviste antes de generar el archivo para elegir:
- **Audiencia y extensión** (ej. equipos docentes, autoridades o taller práctico).
- **Paleta de bajo cansancio ocular** (*Gris niebla*, *Azul noche profundo*, *Oliva/Salvia claro*, *Pizarra nocturna suave*, *Papel marfil cálido* o *Grafito cálido oscuro*).
- **Composición visual** (grilla modular, barra lateral asimétrica, pestañas superiores con *watermark*, entre otras).

### Paso 3: Generación automática y entrega
El sistema construye la estructura `1920×1080`, sintetiza la narración por diapositiva con voz neuronal (`edge-tts`), la embebe en **Base64** dentro del mismo HTML y agrega los controles de reproducción, subtítulos e interactividad.

---

## 2. Características de las presentaciones HTML5 dinámicas

Cada presentación generada por el Tutor Multiuso incluye:

1. **Autocontención total (Zero-CDN):** Todo el diseño (CSS), la lógica (JavaScript), los gráficos (SVG) y las pistas de audio MP3 viven dentro de un **único archivo `.html`**. Funciona 100% offline.
2. **Escenario fijo 16:9 (`1920×1080`):** Se escala proporcionalmente a cualquier pantalla (monitor, proyector, tablet o teléfono) sin romper ni desordenar la maquetación.
3. **Narración integrada con controles:** Reproducción por diapositiva (`P` / `Espacio`), ajuste de velocidad (`0.9x` a `1.25x`), auto-avance y subtítulos sincronizados en pantalla (`S`).
4. **Animaciones suaves:** Entradas escalonadas (`staggered reveal`), trazados SVG y transiciones pensadas para guiar la atención sin fatigar la vista.
5. **Interactividad real:** *Drilldowns* (fichas desplegables al clic), comparadores locales, mini-trivias de comprobación con retroalimentación inmediata y **audio táctil procedural** (Web Audio API, silenciable con `SFX: ON/OFF`).

---

## 3. Por qué superan a PPT / Google Slides y representan el futuro

Las presentaciones tipo PowerPoint (`.ppt`/`.pptx`) o Google Slides nacieron como **proyectores de láminas estáticas** pensadas para acompañar a un orador presencial. En la educación a distancia y el trabajo asincrónico actual, ese modelo muestra limitaciones estructurales frente al estándar web HTML5.

| Criterio | PPT / Google Slides (El pasado) | HTML5 Dinámico Narrado (El futuro) |
| :--- | :--- | :--- |
| **Naturaleza del archivo** | Láminas estáticas dependientes de software propietario o conexión. | Aplicación web universal ejecutable en cualquier navegador, 100% offline. |
| **Voz y accesibilidad** | Requiere grabar videos pesados aparte o leer texto plano en silencio. | **Voz neuronal embebida** + subtítulos opcionales + control de velocidad. |
| **Interactividad** | Lineal y pasiva; no permite *drilldowns* ni autoevaluaciones nativas ricas. | **Interactiva:** fichas expandibles, mini-trivias y retroalimentación inmediata. |
| **Portabilidad en LMS** | En Moodle obliga a descargar archivos o abrir visores externos lentos. | Se incrusta o abre directo en Moodle/SCORM sin dependencias externas. |
| **Mantenimiento** | Editar un guion o estilo implica reexportar videos pesados. | Código limpio y modular: actualizar un texto o regenerar una pista toma segundos. |

En síntesis, las presentaciones HTML5 dinámicas dejan atrás el paradigma de la "diapositiva impresa en pantalla" para convertirse en **objetos de aprendizaje autónomos, accesibles y multimodales**.
