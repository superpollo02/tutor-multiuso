# Guión de Narración — Webinar 25.6 (De Cuestionarios Moodle a Trivias Interactivas con IA)

> **Estado:** Borrador listo para revisión del usuario antes de sintetizar audio.
> **Criterio aplicado:** Se limpiaron acotaciones internas (*"El orador expone..."*, *"Contenido visual:"*), apuntes sueltos y errores de tipeo; se redactó en primera persona natural; y se inspeccionaron visualmente las diapositivas **3, 14, 16 y 17** que no tenían notas del orador.

---

## Slide 1 · Bienvenida y presentación
Hola a todos y bienvenidos a este nanocurso en el que voy a tratar de mostrar todo de manera ágil, para luego dar espacio a preguntas. El propósito principal aquí es desmitificar un flujo de trabajo: automatizar la conversión de cuestionarios usando inteligencia artificial se puede hacer de manera atractiva y sin perder el control humano.

## Slide 2 · El problema del cuestionario tradicional
Pensemos por un momento en la experiencia de completar un cuestionario en línea tradicional. Aunque los formatos estándar cumplen su función básica, resultan visualmente monótonos y no logran captar la atención. A pesar de los cambios estéticos en la versión 5 de Moodle, los cuestionarios siguen viéndose prácticamente igual que en 2010. Hoy consumimos información en entornos dinámicos y llenos de estímulos visuales, por lo que volver a una pantalla blanca con texto plano desmotiva y genera fatiga visual incluso antes de leer la primera pregunta.

## Slide 3 · ¿Cuál versión de Moodle es?
Miren esta captura y pregúntense: ¿cuál versión de Moodle es? En realidad, es muy difícil distinguirlo, porque todos los cuestionarios en Moodle se ven igual. Esa falta de diferenciación visual hace que cada módulo, cada semana y cada examen parezcan una copia idéntica del anterior.

## Slide 4 · Contraste: del formulario plano a la trivia animada
Aquí vemos el contraste. Si aplicamos una estrategia de gamificación con colores, estilos y animaciones, mejoramos la retención de la atención y el ánimo del estudiante. No es lo mismo responder treinta preguntas en un cuestionario plano que participar en una trivia animada que podemos diseñar desde cero e integrar en Moodle con calificación. A lo largo de este recorrido vamos a ver la metodología para transformar formularios aburridos en experiencias interactivas usando inteligencia artificial.

## Slide 5 · Ejemplo de trivia interactiva (Carnival Quiz)
Cuando pasamos a una aplicación web interactiva tipo trivia, la experiencia de aprendizaje cambia por completo. Presenta una estética gamificada, similar a un programa de concursos, con retroalimentación inmediata, colores vibrantes y una estructura pensada para sostener la atención. La motivación aumenta porque la evaluación deja de sentirse como un examen frío y se convierte en un desafío interactivo.

## Slide 6 · El flujo de trabajo completo
Nuestro mapa de ruta tiene seis pasos claros: primero, tener el cuestionario listo; segundo, la preparación y extracción con inteligencia artificial; tercero, pasar de texto a código HTML; cuarto, el empaquetado SCORM; quinto, la integración en Moodle; y sexto, la personalización y sus beneficios. Es un proceso secuencial y accesible que no requiere experiencia técnica ni conocimientos de programación.

## Slide 7 · Fase inicial: configurar el asistente
En esta primera fase vamos a crear nuestro asistente reutilizable. En Gemini creamos un nuevo GEM y pegamos el system prompt. En Claude vamos a la sección de personalización y subimos la skill correspondiente.

## Slide 8 · Extracción con IA y validación humana
Una vez configurado el asistente, le subimos nuestra fuente y le pedimos que extraiga el texto, revise la ortografía y genere un cuestionario de opción múltiple con opciones y retroalimentación. Aquí hay una regla de oro: no avanzar todavía a generar código. La inteligencia artificial es rápida, pero puede cometer errores o inventar datos. Por eso la revisión humana en este punto es obligatoria: leemos cada pregunta, verificamos que las opciones sean claras y que el feedback aporte valor real. Recién cuando aprobamos todo, pasamos a la fase visual.

## Slide 9 · De preguntas aprobadas a WebApp HTML
Las preguntas aprobadas dejan de ser texto plano y se transforman en una aplicación web interactiva de estilo neón. Se incorporan elementos clave como barras de progreso dinámicas y sistemas de bloqueo que evitan responder dos veces por accidente. Antes de empaquetar, hacemos una breve revisión visual. La ventaja es clara: la inteligencia artificial genera todo el código HTML y los estilos, así que requiere cero programación manual y nos permite concentrarnos en la experiencia de aprendizaje.

## Slide 10 · Empaquetado SCORM
Con la aplicación web ya codificada, el siguiente paso es empaquetarla en formato SCORM para que Moodle la reconozca y registre las calificaciones sin fricciones. Pueden imaginarlo como un sobre digital inteligente: transporta la trivia y, cuando el estudiante termina, envía el puntaje automáticamente al libro de calificaciones. Dentro de ese sobre van dos archivos obligatorios: `imsmanifest.xml` e `index.html`. Hay que seleccionarlos y comprimirlos juntos directamente en un archivo `.zip` estándar, no `.rar`, para que la plataforma lo reconozca al primer intento.

## Slide 11 · Integración en Moodle
Llegamos a la integración en Moodle. Para cerrar el ciclo, volvemos a la plataforma, añadimos una actividad de tipo Paquete SCORM y subimos el archivo `.zip` que acabamos de crear. En la configuración final hay algunos parámetros importantes que conviene ajustar.

## Slide 12 · Parámetros clave en Moodle
Los tres ajustes clave son: abrir en una ventana nueva, establecer la calificación máxima en 100 y configurar que los intentos registren el puntaje más alto. Abrir en ventana nueva es fundamental porque saca al estudiante del entorno tradicional de Moodle, elimina distracciones y crea una experiencia inmersiva a pantalla completa, como si estuviera usando una aplicación independiente.

## Slide 13 · Personalización total y beneficios
Todo el diseño es completamente personalizable: si quieren sumar los colores de su institución o el logotipo, simplemente se lo piden a la inteligencia artificial en el prompt. Los beneficios de este flujo son contundentes: cero codificación manual, un proceso completo que toma apenas entre quince y veinte minutos y un resultado adaptado a su identidad visual.

## Slide 14 · Guía maestra de resumen
En esta guía maestra resumimos todo el proceso de un vistazo: el flujo de tres etapas desde la extracción y validación hasta la integración en Moodle; la comparativa entre el cuestionario estándar —monótono y lento de armar— y la trivia interactiva creada con inteligencia artificial en quince a veinte minutos; y los tres pilares del éxito: eficiencia sin programación, personalización total y checkpoints de calidad.

## Slide 15 · Ajustes estéticos y funcionales mediante indicaciones simples
Recuerden que cualquier ajuste estético o institucional puede pedirse con indicaciones simples en lenguaje natural: cambiar la paleta de colores o el estilo visual, agregar logos, modificar los textos de retroalimentación o adaptar la cantidad de opciones de cada pregunta.

## Slide 16 · Materiales descargables y consigna
Para implementar este flujo en sus propios cursos tienen tres materiales descargables: los prompts de configuración, el checklist paso a paso y un cuestionario fuente de ejemplo. La consigna de este nanocurso es simple: apliquen este flujo a su propio material y suban el paquete SCORM a su entorno de prueba.

## Slide 17 · Cierre y resolución de dudas
Para finalizar, abrimos el espacio de preguntas frecuentes sobre la implementación: si funciona en otras versiones de Moodle, si se puede usar ChatGPT en lugar de un GEM, o cómo gestionar las imágenes dentro del código. Pueden abrir su micrófono o usar el chat para consultar. Ojalá este recorrido les haya sido de mucha utilidad para sus propios proyectos, y muchísimas gracias por acompañarme.
