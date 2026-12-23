# Fuente: Estructura Tripartita del Aula Virtual

> Copia textual de referencia del documento provisto por el usuario (`estructura tripartita del Aula Virtual.txt`), preservada en el repositorio para trazabilidad y mantenimiento de las presentaciones.

la estructura tripartita del aula (o de cada unidad didáctica) es el modelo instruccional estandarizado para organizar el aprendizaje en Moodle de forma predecible y secuencial
Este esquema exige que cada módulo o sección temática se divida estrictamente en tres componentes consecutivos:
1. La Clase,
2. La Lectura
3. La Práctica

## 1. Desglose de los Tres Componentes de la Estructura

* **1.1. La Clase (Dimensión Teórica y Audiovisual):**
  * Es el espacio de presentación del tema a cargo del docente o mediante recursos multimedia
  * Incluye al menos 1 (una) video-leccione/s narradas o grabaciones de audio nativo (podcasts) con una duración recomendada de 20 a 30 minutos como máximo.

* **1.2. La Lectura/s (Dimensión de Profundización):**
  * Consiste en la entrega de bibliografía mediada y seleccionada para el entorno virtual.
  * Se promueve el uso del Recurso Libro en Moodle, el cual permite la importación directa de archivos de Word. Esto conserva estilos tipográficos, tablas y colores de texto que el editor nativo de Moodle no permite configurar de forma estándar.
  * También se pueden utilizar páginas nativas o carpetas organizadas con documentos PDF descargables.
  * También se pueden usar textos creados a partir de objetos scorm y archivos html agregados como documentos adjunto a moodle e incrustados para su visualizacion dentro del aula.
  * También se pueden usar enlaces de hipertexto a paginas web con documentos para la visualizacion online.

* **1.3. La Práctica (Dimensión de Aplicación y Autoevaluación):**
  * Es el cierre del bloque mediante actividades formativas autoguiadas y cuestionarios cerrados (de opción múltiple o verdadero/falso) directamente referenciados a los contenidos de la clase y las lecturas
  * Su función no es solo evaluar, sino servir como entrenamiento en la interfaz de Moodle para reducir el estrés del estudiante antes del examen final sumativo.
  * Las opciones de actividad son: 1) cuestionarios multiple choice de 4 opciones y de Verdadero falso con estilo trivia gamificada mediante recurso objeto scorm para moodle y 2) actividad de conectar bloques (titulo del concepto y su significado) con estilo gamificado trivia mediante recurso objeto scorm para moodle.

## 2. Propósito Pedagógico y Andragógico

* **Reducción de la carga cognitiva:** Al repetir siempre la misma secuencia (Clase → Lectura → Práctica), el estudiante adulto no gasta energía mental tratando de averiguar cómo navegar la plataforma, sino que se concentra exclusivamente en el contenido.
* **Predictibilidad ambiental:** Los adultos prefieren un entorno ordenado y previsible antes que cambios visuales drásticos o "raptos de originalidad" que dificulten la localización del material.
* **Mitigación del abandono:** En cursos autoadministrados, la tasa de deserción suele rondar el 70%. Dividir el aprendizaje en pequeños hitos de autoevaluación parcial evita la acumulación masiva de contenidos al final del curso y mantiene al cursante motivado en el día a día.

## Implementación Técnica en Moodle

### 1. Configuración General del Aula (Entorno y Navegación)
* **Formato del curso:** Seleccionar Secciones personalizadas (la estructura vertical clásica por unidades) o Formato de botones. Es fundamental definir el formato al momento de crear el aula antes de agregar contenidos para evitar la pérdida de información o quiebres estructurales.

### 2. Ajustes de Moodle para "1. LA CLASE"
* **Recurso URL / Video-Lección:** En la sección Apariencia ➔ Mostrar, elegir obligatoriamente la opción "Abrir en ventana nueva". Esto impide que los cursantes cierren la sesión de Moodle por error al finalizar la lectura o reproducción de un recurso externo.
* **Recurso Página / Audios nativos:** Permite incorporar mensajes de voz o podcasts explicativos grabados directamente desde la computadora mediante el botón de micrófono del editor nativo.
* **Accesibilidad visual:** Marcar las imágenes o banners de encabezado como "solo decorativas" para optimizar la compatibilidad y accesibilidad del aula.

### 3. Ajustes de Moodle para "2. LA LECTURA"
* **Recurso Libro (Importación desde Word):** Crear un recurso Libro e importar los capítulos directamente desde archivos de Word. Esta función mantiene colores de texto (como rojo o celeste), estilos gráficos complejos y tablas estructuradas que el editor HTML nativo de Moodle no puede replicar directamente.
* **Recurso Carpeta:** Si se entregan múltiples documentos complementarios en PDF, agruparlos dentro de un recurso Carpeta para mantener limpia la página principal del curso.

### 4. Ajustes de Moodle para "3. LA PRÁCTICA" (Cuestionarios Formativos)
* **Depuración de enunciados:** Eliminar la numeración rígida en los títulos o enunciados de los reactivos (borrar identificadores como "P1" o "Pregunta 1"). Esto evita confusiones cuando Moodle altere el orden de las preguntas.
* **Comportamiento al azar (Anti-trampa):** Activar la opción "Ordenar al azar" para que cada cursante reciba una secuencia desordenada de preguntas y opciones.
* **Calificación e intentos:** Parametrizar la nota mínima de aprobación (ej. 6 o 7 sobre 10), fijar los intentos permitidos (ej. sin límite o 2-3 intentos para promover el entrenamiento) y seleccionar el método de calificación "Calificación más alta".
* **Retroalimentación (Feedback):** Configurar mensajes de retroalimentación pedagógica inmediata para que la autoevaluación funcione como un proceso de aprendizaje guiado ante cada acierto o error.

## Flujo Instruccional

1. INICIO DE UNIDAD
2. 1. LA CLASE (Dimensión Audiovisual y Explicativa)
3. 2. LA LECTURA (Dimensión de Profundización)
4. 3. LA PRÁCTICA (Dimensión de Evaluación Formativa)
5. REPETICIÓN EN CADA UNIDAD TEMÁTICA DEL CURSO
6. HITO DE ACCESO: Restricciones de Aprobación Cruzada
7. EXAMEN FINAL SUMATIVO

## Detalle por Componente

### 1. La Clase (Dimensión Audiovisual y Explicativa)
* **Introducción Conceptual:** Es el punto de entrada a la unidad y constituye la instancia de mediación docente donde se presentan, sintetizan y contextualizan los núcleos temáticos principales. Su objetivo es despertar el interés, orientar la ruta de aprendizaje y estructurar los conceptos fundamentales antes de abordar la literatura teórica. Desde la perspectiva andragógica, combina estímulos auditivos y visuales para facilitar la retención en estudiantes adultos.
* **Elementos en el Aula Virtual:**
  * OBLIGATORIO: Video-Lección Narrada (.mp4): Grabación docente (grabada en PowerPoint o editada externamente) de 20 a 30 minutos máximo, con apoyo visual, puntero y cámara web.
  * OPCIONAL: Diapositivas de Apoyo (PDF): Documento sintético descargable para repaso rápido.

### 2. La Lectura (Dimensión de Profundización)
* **Introducción Conceptual:** Representa el pilar de profundización teórica y conceptual de la unidad. En esta etapa, el estudiante asimila el marco doctrinal, normativo o técnico mediante materiales escritos especialmente curados y mediados pedagógicamente. Busca desarrollar la capacidad analítica del alumno a su propio ritmo, ofreciendo una experiencia de lectura fluida que respeta la jerarquía del contenido sin sobrecargar la pantalla principal de la plataforma.
* **Elementos en el Aula Virtual:**
  * Recurso Libro de Moodle: Estructura modular importada directamente desde archivos de Word para preservar estilos gráficos avanzados, tablas de datos y destacados tipográficos.
  * Carpeta de Lecturas Complementarias: Documentos PDF organizados para su descarga e impresión.
  * Recursos SCORM con bibliografía mediada en documento HTML incrustados para su visualización dentro del aula.
  * Enlaces web a documentos externos.

### 3. La Práctica (Dimensión de Evaluación Formativa)
* **Introducción Conceptual:** Es la fase de consolidación formativa y entrenamiento. Consiste en la aplicación de cuestionarios breves de autoevaluación diseñados no para sancionar, sino para verificar la comprensión de la clase y las lecturas. Funciona como un mecanismo de retroalimentación inmediata que fortalece la retención y familiariza al alumno con la interfaz y dinámica de examen, reduciendo la ansiedad académica antes de las instancias sumativas.
* **Elementos en el Aula Virtual:**
  * Cuestionario Formativo en formato de trivia gamificada mediante recurso SCORM: Reactivos de opción múltiple o verdadero/falso cargados masivamente mediante IA. Se adjunta en su descripción la consigna acerca de la ventana de tiempo, calificación mínima y otras informaciones de importancia académica.
  * Configuración Andragógica: Preguntas al azar, límite de tiempo adaptativo y retroalimentación explícita pedagógica ante cada acierto o error.

## Articulación con el Examen Final Sumativo y Certificación

1. **Condicionamiento por Restricción de Acceso:** El Examen Final permanece bloqueado con un icono de candado visual hasta que el estudiante alcance un porcentaje mínimo de aprobación (por ejemplo, 60% o 70%) en los cuestionarios formativos de cada unidad previa.
2. **Examen Final Sumativo:** Evaluación global con banco de preguntas aleatorizado, límite temporal estricto (45-50 min), una sola calificación definitiva o método de calificación más alta y paginación estructurada.
3. **Consigna académica:** Se adjunta un texto explicativo dentro del formato trivia con la consigna académica para realizar la actividad, incluyendo la duración en minutos, número de intentos, calificación mínima para aprobarlo y toda otra información necesaria para realizar la actividad.
