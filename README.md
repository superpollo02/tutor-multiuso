# Tutor Multiuso

Repositorio de recursos instruccionales, presentaciones interactivas y libros de estudio autónomos en HTML sin dependencias de servidor.

> También disponible en formato Word: [`README.docx`](./README.docx).

## Contenido del repositorio

| Ruta | Descripción |
| --- | --- |
| `presentacion-estructura-tripartita.html` | Presentación interactiva en 16:9 (1920×1080) sobre la **Estructura Tripartita del Aula Virtual en Moodle** (*La Clase*, *La Lectura* y *La Práctica*). No requiere instalación ni compilación. |
| `guion-estructura-tripartita.md` | Guión completo slide por slide (10 diapositivas) en Markdown para lectura, narración o impresión. |
| `docs/MANUAL-DE-USO.md` | Guía rápida en español sobre cómo crear libros interactivos con *Teach Me Everything* (propósitos, estilos visuales, funciones y flujo de trabajo). |
| `libros/hebreo-vol1/` | Libro interactivo **Hebreo desde cero · Volumen 1** (capítulos 1 a 10). Incluye `index.html`, `book.json`, `topics/*.json`, `gen.py` y `widgets/hebreo.js`. |
| `kit-aula-nueva.zip` | Paquete empaquetado de la skill `kit-aula-nueva` (`SKILL.md`, `references/agents.yaml`, `references/tasks.yaml`). |
| `teach-me-everything/` | Repositorio externo embebido ([`atharva557/teach-me-everything`](https://github.com/atharva557/teach-me-everything.git)) utilizado como referencia del flujo de generación de libros. |
| `README.docx` | Versión en documento Word de esta documentación. |

## Cómo usar cada componente

### 1. Presentación: Estructura Tripartita del Aula Virtual
1. Abrí `presentacion-estructura-tripartita.html` directamente en un navegador moderno.
2. Navegá entre las 10 diapositivas con las flechas del teclado (`←` / `→`), `Espacio`, `Re Pág` / `Av Pág` o los botones inferiores.
3. Presioná **`G`** o hacé clic en **Guión [G]** para mostrar u ocultar el panel con el guión explicativo correspondiente a la diapositiva activa.
4. Para imprimir o exportar a PDF, usá la función de impresión del navegador (`Ctrl+P` / `Cmd+P`): el estilo `@media print` acomoda una diapositiva 1920×1080 por página y oculta los controles y el panel de guión.

Los temas cubiertos en la presentación son: portada, visión general de los tres pilares, propósito pedagógico y andragógico, flujo instruccional completo, ajustes técnicos de *La Clase*, *La Lectura* y *La Práctica*, configuración general del aula en Moodle y articulación con el Examen Final Sumativo.

### 2. Libro interactivo: Hebreo desde cero · Volumen 1
- **Lectura directa:** abrí `libros/hebreo-vol1/index.html` en la PC o en el celular.
- **Regenerar datos JSON:** si modificás el contenido en `libros/hebreo-vol1/gen.py`, ejecutá:
  ```bash
  python libros/hebreo-vol1/gen.py
  ```
  El script actualiza `book.json` y los 10 archivos dentro de `libros/hebreo-vol1/topics/`.
- **Características habilitadas en `book.json`:** tres niveles de explicación (`simple`, `detailed`, `eli5`), ejemplos paso a paso, cuestionarios, tarjetas de repaso (*flashcards*), resumen rápido, mapa de temas, citas y widgets interactivos en `widgets/hebreo.js`.

### 3. Manual de uso y Kit Aula Nueva
- Consultá [`docs/MANUAL-DE-USO.md`](./docs/MANUAL-DE-USO.md) para ver la guía rápida de *Teach Me Everything* (datos necesarios, modos de estudio y consejos).
- El archivo `kit-aula-nueva.zip` contiene la definición de la metodología (`SKILL.md`) junto con la configuración de agentes y tareas (`references/agents.yaml` y `references/tasks.yaml`).

## Nota sobre `teach-me-everything/`
La carpeta `teach-me-everything/` está registrada en Git como repositorio embebido (`gitlink`, modo `160000`) apuntando al proyecto externo [`atharva557/teach-me-everything`](https://github.com/atharva557/teach-me-everything.git). Al clonar este repositorio sin inicializar submódulos, esa carpeta queda vacía; se conserva la referencia al origen.

## Repositorio remoto
- **GitHub:** https://github.com/superpollo02/tutor-multiuso.git
- **Rama principal:** `main`
