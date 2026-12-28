# Notas del Orador (Editables) — Webinar 25.6

> **Paso A:** Revisá y editá libremente las notas de cada diapositiva. Cuando me devuelvas este archivo con tus cambios, lo voy a transformar en el guión limpio (`docs/guion-webinar-25-6.md`) y recién después regenero los audios y el HTML.

## Slide 1
Hola a todos y bienvenidos a este nanocurso en el que voy a tratar de mostrar todo de manera ágil, para luego dar espacio a preguntas. El proposito principal aquí es desmitificar un flujo de trabajo. Automatizar la conversión de cuestionarios usando inteligencia artificial se puede hacer de manera atractiva y sin perder el control humano:

## Slide 2

Pensemos por un momento en la experiencia de completar un cuestionario en línea tradicional.
Es un hecho innegable que los formatos estándar en las plataformas educativas, aunque cumplen su función básica, resultan visualmente monótonos. Simplemente no logran captar la atención.A pesar de los cambios estéticos en la versión 5 de Moodle, los cuestionarios siguen siendo igual que el moodle que usaba en 2010. 
Pero hoy en día consumimos información en entornos dinámicos, rápidos y llenos de estímulos visuales, por lo que volver a una pantalla blanca con texto plano se siente casi como un retroceso.
Necesitamos una actualización urgente que no solo es estética, sino funcional también, porque  la interfase del cuestionario también es factor desmotivador. 

La falta de diferenciación visual en las herramientas nativas impacta directamente en la experiencia de quien está aprendiendo.
Cuando cada módulo, cada semana y cada examen lucen exactamente igual, se genera una fatiga visual tremenda.
El aburrimiento se instala incluso antes de leer la primera pregunta.

## Slide 3 · ¿Cuál versión de Moodle es?
> *Estado: Sin notas en el PowerPoint original (podés escribir tus apuntes o dejarla vacía para redactar el guión desde la imagen).*

[Escribir notas aquí o dejar vacío]

## Slide 4
> *Estado: Requiere revisión — Tiene acotación en tercera persona ('El orador expone...').*

El orador expone el problema de la falta de diferenciación visual y cómo esto afecta la experiencia del estudiante 
Si aplicamos una estrategia de gamificación, que integre la posibilidad de agregar estilos e colores, animaciones, colabora en la retención de atención y en el ánimo del estudiante ya que no es lo mismo responder 30 preguntas de cuestionario plano moodle que participar de una trivia animada no solo con apps como Mentimeter y Kahoot sino que podemos diseñar las propias desde 0 y poder ponerlas en Moodle, así valen como evaluaciones (con calificación).
Aquí se muestra el contraste. "Del otro vemos el después, un salto cualitativo impresionante hacia una aplicación web altamente interactiva. Hablamos de un diseño que parece sacado de un programa de concursos de la televisión con colores vivos, animaciones fluidas, y retroalimentación instantánea"  Esta nueva web app tiene una "estética gamificada" que dispara la motivación .

A lo largo de este análisis vamos a desglosar una metodología para transformar esos formularios aburridos en experiencias vibrantes y verdaderamente cautivadoras, usando inteligencia artificial.
Vamos a ver cómo elevar ese diseño pedagógico para que el aprendizaje sea inmersivo desde el mismísimo primer clic.

## Slide 5

Cuando pasamos a una web app interactiva tipo Trivia, la psicología del aprendizaje cambia por completo. Presenta una estética gamificada, parecida a un programa de televisión competitivo.
Ofrece retroalimentación en el momento, colores vibrantes y una estructura diseñada a medida para lograr una alta retención del conocimiento.
La motivación se dispara porque la evaluación deja de sentirse como un examen
frío y se convierte en un desafío interactivo.
Esto nos demuestra porqué estas herramientas están revolucionando la validación del
aprendizaje hoy en día.

## Slide 6

Nuestro mapa de ruta para lograr está transformación es bastante claro.
Primero, tener el cuestionario listo 
Segundo, la preparación y extracción con IA.
Tercero, cómo pasar de texto a código HTML.
Cuarto, el empaquetado SCORM.
Quinto, la integración en Moodle.
sexto, la personalización y sus beneficios.

Es un proceso secuencial y accesible para crear evaluaciones.
Lo brillante de seguir este enfoque paso a
paso es que elimina por completo la necesidad de tener experiencia técnica
previa.No hay que ser desarrollador de software.
El texto se vuelve pregunta, la pregunta se vuelve código y el código se vuelve un paquete interactivo listo para usar en cuestión de minutos.

## Slide 7

En esta fase inicial vamos a crear nuestro asistente Gemini GEM o Skill de Claude.
En Gemini creamos un nuevo GEM y pegamos el System Prompt. en Claude vamos a la personalización y le subimos el skill.

## Slide 8
> *Estado: Requiere revisión — Tiene encabezado interno ('Lo que va en este paso: Bloque 3...').*

Lo que va en este paso: Bloque 3. Se explica cómo la IA extrae el texto, filtra ortografía, redacta opciones y feedback 3. Se enfatiza la regla de oro: no avanzar a generar código 
Una vez terminado le subimos una fuente y le pedimos que genere un cuestionario multiple choice con indicaciones concretas y específicas.

La inteligencia artificial es brillante, sí, pero no es infalible y puede tener  alucinaciones, inventando datos que suenan convincentes pero que pedagógicamente son incorrectos.
Para mantener la integridad del aprendizaje, la intervención humana en este punto es obligatorio.
El criterio educacional es irreemplazable para asegurar que todo sea preciso y coherente mucho antes de escribir una sola línea de código.
La IA actúa rapidísimo y estructura el contenido  al instante, pero necesita supervisión experta.
Hay que tomarse un ratito para leer cada pregunta, verificar que las opciones múltiples sean justas y asegurar que la retroalimentación generada aporte verdadero valor si alguien se equivoca.
Una vez que este filtro de calidad se completa y estamos conformes, el proyecto tiene luz verde absoluta para dar el gran salto hacia la fase visual.

## Slide 9

De Preguntas a WebApp HTML

Las preguntas que acabamos de aprobar dejan de ser texto plano y se transforman en una
vibrante web app de estilo neon. Se incorporan automáticamente elementos
interactivos vitales que mantienen la tensión a tope, como barras de progreso
dinámicas que se mueven en tiempo real y sistemas de bloqueo superinteligentes que
impiden votar dos veces por accidente. 
Justo antes de empaquetar este código base interactivo, tenemos otra pequeña revisión. la
inteligencia artificial se encarga de generar la totalidad del código HTML y los
estilos visuales complejos.
Esto significa que el proceso requiere absolutamente cero programación manual.
Tradicionalmente, crear una interfaz hermosa, responsiva y con retroalimentación instantánea
implicaba contratar a alguien de desarrollo web o pasar semanas aprendiendo a programar.
Ahora, todo ese trabajo pesado queda delegado a la máquina.
El diseño impecable y las transiciones suaves se materializan simplemente pidiéndolo en lenguaje
natural, permitiendo enfocarnos únicamente en la experiencia de aprendizaje.

Lo que nos lleva al paso cuatro, empaquetado SCORM, preparando todo para nuestra
plataforma de aprendizaje.
.

## Slide 10

Con nuestra pequeña obra maestra visual ya codificada por la IA, el siguiente paso es tomar ese código generado y empaquetarlo en un formato estructurado para que la plataforma institucional pueda leer y procesar sin fricciones. A veces estas siglas técnicas generan un poco de intimidación, pero SCORM es  simplemente un estándar que permite que el contenido web interactivo se comunique de manera fluida y registre calificaciones en la plataforma. Para conceptualizarlo, imaginemos que el formato SCORM es un sobre digital altamente inteligente. no solo transporta nuestra trivia visualmente atractiva, sino que también tiene la capacidad de hablar en segundo plano con el libro de calificaciones del curso. Así cuando se completa la última pregunta, el puntaje viaja de regreso y se anota solito, cerrando el ciclo de evaluación sin tener que mover un solo dedo. 
Al abrir ese sobre digital inteligente, vamos a encontrar dos archivos obligatorios y súper específicos, uno llamado imsmanifest.xml y el documento index.html.
El procedimiento correcto consiste en comprimir ambos elementos de manera exclusiva dentro de un archivo .zip (no rar) estándar. Detenernos en este detalle organizativo es clave porque nos ahorran contables dolores de cabeza. Para evitar errores de compresión y esos frustrantes mensajes de error al subir el archivo, solo debemos seleccionar los archivos necesarios y comprimirlos directamente juntos. Esto garantiza que el sistema va a reconocer el paquete en el mismísimo primer intento, asegurando una integración completamente limpia en segundos.

## Slide 11

Llegamos a la integración en Moodle y configuraciones finales.
Para completar nuestro ecosistema y cerrar el ciclo, es momento de regresar a moodle,
añadir una actividad de paquete scorm y subir ese archivo SCORM que acabamos de comprimir. 
Durante esta configuración final en la plataforma, existen ciertos parámetros que se debe tener en cuenta.

## Slide 12

Se trata de configurar la apariencia para que se abra en una ventana nueva, establecer la calificación máxima en 100 y definir que los intentos registren siempre el puntaje más alto.Detengámonos un instante en esto de abrir una ventana nueva, porque es vital. Al seleccionar esta opción, sacamos por completo a la persona del entorno visual tradicional de Moodle.  Se crea la ilusión perfecta de estar ingresando a una aplicación de alto presupuesto totalmente independiente.Evita cualquier distracción visual y garantice una experiencia completamente inmersiva, permitiendo que la trivia ocupe la pantalla completa del navegador de principio a fin.

## Slide 13
> *Estado: Requiere revisión — Tiene apuntes repetidos y fragmentos sueltos.*

cero codificación manual, un proceso completo que toma apenas entre 15 y 20 minutos y un diseño 100% personalizable
"Es 100% personalizable. Si quieren sumar los colores de la institución o el logo, se lo piden a la IA en el prompt y ya está 


Finalmente, personalización total.
Y los beneficios de este resultado final.
Todo este nivel de desarrollo permite una flexibilidad asombrosa.
Detalles que antes eran superrígidos, como las paletas de colores corporativas,
la inserción de logotipos o el estilo de los textos, ahora pueden modificarse a 
voluntad utilizando simples comandos de texto descriptivo.
Los beneficios de este flujo de trabajo transforman  radicalmente la realidad
de cualquier diseño.
Cero codificación manual, un proceso completo que toma apenas 
entre 15 y 20 minutos, y un diseño 100% personalizable. 
La conclusión a la que nos lleva todo esto es contundente.
Lo que tradicionalmente ha sido una tarea monótona de muchísimas horas para
configurar un cuestionario estándar y poco estimulante, se convierte hoy en un
proceso rapidísimo, creativo y profundamente empoderador.
Representa una evolución espectacular que democratiza el diseño interactivo,
maximizando el tiempo y multiplicando el compromiso de quienes aprenden de
una forma sin precedentes.

## Slide 14
> *Estado: Guión creado a partir de la imagen (Guía Maestra).*

En esta guía maestra resumimos todo el proceso de un vistazo: el flujo de tres etapas desde la extracción y validación hasta la integración en Moodle; la comparativa entre el cuestionario estándar —monótono y lento de armar— y la trivia interactiva creada con inteligencia artificial en quince a veinte minutos; y los tres pilares del éxito: eficiencia sin programación, personalización total y checkpoints de calidad.

## Slide 15
> *Estado: Requiere revisión — Tiene encabezado interno ('Contenido visual:') y cierre mezclado.*

todo el aspecto estético e institucional puede pedirse a la IA mediante indicaciones simples

Contenido visual: Lista de ideas: Cambiar paleta de colores/estilo, agregar logos, 
modificar feedback
adaptar cantidad de opciones
"Ojalá este recorrido les haya sido de mucha utilidad para sus propios proyectos" 17. "Muchísimas gracias por acompañar esta explicación visual

## Slide 16
> *Estado: Guión creado a partir de la imagen (Materiales descargables y consigna).*

Para implementar este flujo en sus propios cursos tienen tres materiales descargables: los prompts de configuración, el checklist paso a paso y un cuestionario fuente de ejemplo. La consigna de este nanocurso es simple: apliquen este flujo a su propio material y suban el paquete SCORM a su entorno de prueba.

## Slide 17
> *Estado: Guión creado a partir de la imagen (Resolución de dudas y cierre).*

Para finalizar, abrimos el espacio de preguntas frecuentes sobre la implementación: si funciona en otras versiones de Moodle, si se puede usar ChatGPT en lugar de un GEM, o cómo gestionar las imágenes dentro del código. Pueden abrir su micrófono o usar el chat para consultar. Ojalá este recorrido les haya sido de mucha utilidad para sus propios proyectos, y muchísimas gracias por acompañarme.
