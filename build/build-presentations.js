/**
 * Generador unificado de las dos versiones interactivas (Zero-CDN, 1920x1080):
 *  1) presentacion-estructura-tripartita-aula.html   (autoexplicable, SIN guión)
 *  2) presentacion-estructura-tripartita-video.html  (CON guión y ayudas de grabación)
 *
 * Ejecutar: node build/build-presentations.js
 */

const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');

// =========================================================================
// CONTENIDO CENTRALIZADO (fiel a docs/fuente-estructura-tripartita.md)
// =========================================================================
const DRILLDOWNS = {
  'pilar-clase': {
    breadcrumb: 'Unidad Didáctica › 1. La Clase',
    accent: 'clase',
    tag: 'Dimensión Teórica y Audiovisual',
    title: '1. La Clase',
    lead: 'Punto de entrada a la unidad e instancia de mediación docente que sintetiza y contextualiza los núcleos temáticos antes de abordar la lectura.',
    sections: [
      {
        heading: 'Propósito andragógico',
        bullets: [
          'Despertar el interés y orientar la ruta de aprendizaje desde el inicio.',
          'Estructurar los conceptos fundamentales antes de la literatura teórica.',
          'Combinar estímulos auditivos y visuales para facilitar la retención en adultos.'
        ]
      },
      {
        heading: 'Recursos en Moodle',
        bullets: [
          'OBLIGATORIO — Video-Lección narrada (.mp4): 20 a 30 min máximo, grabada en PowerPoint o editada externamente, con apoyo visual, puntero y cámara web.',
          'Recurso Página / Audios nativos: podcasts explicativos grabados desde el botón de micrófono del editor nativo de Moodle.',
          'OPCIONAL — Diapositivas de apoyo (PDF): documento sintético descargable para repaso rápido.'
        ]
      },
      {
        heading: 'Ajustes técnicos obligatorios',
        bullets: [
          'En Recurso URL / Video-Lección: Apariencia → Mostrar → "Abrir en ventana nueva" para evitar cierres accidentales de sesión.',
          'Accesibilidad visual: marcar imágenes y banners de encabezado como "solo decorativas".'
        ]
      }
    ]
  },
  'pilar-lectura': {
    breadcrumb: 'Unidad Didáctica › 2. La Lectura',
    accent: 'lectura',
    tag: 'Dimensión de Profundización',
    title: '2. La Lectura',
    lead: 'Entrega de bibliografía mediada y seleccionada para que el estudiante asimile el marco doctrinal, normativo o técnico a su propio ritmo.',
    sections: [
      {
        heading: 'Propósito pedagógico',
        bullets: [
          'Desarrollar la capacidad analítica del alumno sin sobrecargar la página principal del aula.',
          'Ofrecer una experiencia de lectura fluida que respete la jerarquía visual del contenido.'
        ]
      },
      {
        heading: 'Alternativas de publicación en Moodle',
        bullets: [
          'Recurso Libro (promovido): importación directa desde archivos de Word, conservando colores de texto (rojo, celeste), tablas y estilos que el editor nativo no configura de forma estándar.',
          'Recurso Carpeta: agrupa múltiples documentos PDF complementarios para descarga e impresión.',
          'SCORM / HTML incrustado: bibliografía mediada agregada como documento adjunto embebido dentro del aula.',
          'Páginas nativas o enlaces de hipertexto hacia documentos externos para lectura online.'
        ]
      }
    ]
  },
  'pilar-practica': {
    breadcrumb: 'Unidad Didáctica › 3. La Práctica',
    accent: 'practica',
    tag: 'Dimensión de Aplicación y Autoevaluación',
    title: '3. La Práctica',
    lead: 'Cierre formativo autoguiado diseñado no para sancionar, sino para verificar la comprensión y entrenar al alumno en la interfaz de Moodle.',
    sections: [
      {
        heading: 'Doble función estratégica',
        bullets: [
          'Fortalecer la retención mediante retroalimentación pedagógica inmediata ante cada acierto o error.',
          'Reducir la ansiedad y el estrés académico antes de enfrentar el examen final sumativo.'
        ]
      },
      {
        heading: 'Dos opciones gamificadas (SCORM)',
        bullets: [
          'Opción 1 — Cuestionario Multiple Choice (4 opciones) y Verdadero/Falso en estilo trivia gamificada mediante recurso objeto SCORM (reactivos cargados masivamente con IA).',
          'Opción 2 — Conectar bloques (título del concepto y su significado) con estilo gamificado trivia mediante recurso objeto SCORM.'
        ]
      },
      {
        heading: 'Consigna obligatoria',
        bullets: [
          'Incluir en la descripción la ventana de tiempo, calificación mínima, intentos y toda información académica relevante.'
        ]
      }
    ]
  },
  'fund-carga': {
    breadcrumb: 'Fundamento Andragógico › Carga Cognitiva',
    accent: 'lectura',
    tag: 'Andragogía · Principio 01',
    title: 'Reducción de la carga cognitiva',
    lead: 'Cada vez que cambia la estructura de un módulo, el cerebro del cursante gasta memoria de trabajo en entender la navegación en lugar del tema.',
    sections: [
      {
        heading: 'Cómo lo resuelve la tríada',
        bullets: [
          'Al repetir siempre la misma secuencia (Clase → Lectura → Práctica), la navegación se vuelve automática.',
          'El estudiante adulto dedica toda su energía mental exclusivamente al contenido disciplinar.'
        ]
      }
    ]
  },
  'fund-predictibilidad': {
    breadcrumb: 'Fundamento Andragógico › Predictibilidad',
    accent: 'clase',
    tag: 'Andragogía · Principio 02',
    title: 'Predictibilidad ambiental',
    lead: 'En formación de adultos, la consistencia visual y estructural supera a la improvisación estética.',
    sections: [
      {
        heading: 'Principio de diseño del aula',
        bullets: [
          'Los adultos prefieren un entorno ordenado y previsible antes que cambios visuales drásticos o "raptos de originalidad".',
          'Cada recurso aparece siempre en el mismo lugar relativo dentro de su unidad, evitando pérdidas de tiempo localizando materiales.'
        ]
      }
    ]
  },
  'fund-abandono': {
    breadcrumb: 'Fundamento Andragógico › Retención',
    accent: 'practica',
    tag: 'Andragogía · Principio 03',
    title: 'Mitigación del abandono (~70%)',
    lead: 'En cursos autoadministrados, la tasa de deserción suele rondar el 70% cuando no existen metas intermedias claras.',
    sections: [
      {
        heading: 'Estrategia de hitos parciales',
        bullets: [
          'Dividir el aprendizaje en pequeños hitos de autoevaluación parcial evita la acumulación masiva de contenidos al final del curso.',
          'Cada práctica cerrada funciona como logro verificable que sostiene la motivación en el día a día.'
        ]
      },
      {
        heading: 'Honestidad del dato',
        bullets: [
          'El único valor cuantitativo citado en el documento fuente es ~70% de deserción en cursos autoadministrados; el simulador de la diapositiva ilustra la diferencia estructural de hitos sin inventar tasas de mejora no medidas.'
        ]
      }
    ]
  },
  'flow-inicio': {
    breadcrumb: 'Flujo Instruccional › Inicio de Unidad',
    accent: 'neutral',
    tag: 'Punto de Partida',
    title: 'Inicio de Unidad Temática',
    lead: 'Cada unidad se configura bajo un formato consistente (Secciones personalizadas o Formato de botones) definido antes de cargar contenidos.',
    sections: [
      {
        heading: 'Checklist de apertura',
        bullets: [
          'Banner o encabezado marcado como "solo decorativo" para accesibilidad.',
          'Orden estricto visible: 1. La Clase → 2. La Lectura → 3. La Práctica.'
        ]
      }
    ]
  },
  'flow-repeticion': {
    breadcrumb: 'Flujo Instruccional › Ciclo Modular',
    accent: 'lectura',
    tag: 'Estandarización',
    title: 'Repetición en cada unidad del curso',
    lead: 'La secuencia tripartita se replica sin variaciones estructurales en todas las unidades temáticas del aula.',
    sections: [
      {
        heading: 'Por qué no alterar el patrón',
        bullets: [
          'Consolida el hábito de estudio autónomo en cursantes adultos.',
          'Permite encadenar restricciones de acceso consistentes hacia el examen final.'
        ]
      }
    ]
  },
  'flow-hito': {
    breadcrumb: 'Flujo Instruccional › Hito de Acceso',
    accent: 'examen',
    tag: 'Restricción Cruzada',
    title: 'Restricciones de Aprobación Cruzada',
    lead: 'Mecanismo de Moodle que mantiene bloqueado el Examen Final con un icono de candado visual hasta cumplir los requisitos previos.',
    sections: [
      {
        heading: 'Regla de desbloqueo',
        bullets: [
          'Exige alcanzar un porcentaje mínimo de aprobación (por ejemplo, 60% o 70%) en los cuestionarios formativos de cada unidad previa.',
          'Garantiza que el estudiante llegue entrenado y familiarizado con la interfaz antes de rendir la instancia sumativa.'
        ]
      }
    ]
  },
  'flow-examen': {
    breadcrumb: 'Flujo Instruccional › Certificación',
    accent: 'examen',
    tag: 'Evaluación Global',
    title: 'Examen Final Sumativo',
    lead: 'Instancia de cierre que integra los contenidos de todas las unidades temáticas bajo reglas estrictas y transparentes.',
    sections: [
      {
        heading: 'Parámetros de configuración',
        bullets: [
          'Banco de preguntas aleatorizado.',
          'Límite temporal estricto: 45 a 50 minutos.',
          'Una sola calificación definitiva o método "Calificación más alta" y paginación estructurada.',
          'Consigna académica adjunta con duración en minutos, intentos, calificación mínima para aprobar y datos necesarios.'
        ]
      }
    ]
  },
  'clase-video': {
    breadcrumb: '1. La Clase › Video-Lección',
    accent: 'clase',
    tag: 'Recurso Obligatorio',
    title: 'Video-Lección Narrada (.mp4)',
    lead: 'Grabación docente realizada en PowerPoint o editada externamente con apoyo visual, puntero y cámara web.',
    sections: [
      {
        heading: 'Criterios de producción',
        bullets: [
          'Duración recomendada: 20 a 30 minutos como máximo.',
          'Presencia de voz docente, apoyo visual claro, puntero para guiar la mirada y cámara web para cercanía.'
        ]
      },
      {
        heading: 'Publicación en Moodle',
        bullets: [
          'Si se vincula como Recurso URL externo: configurar Apariencia → Mostrar → "Abrir en ventana nueva".'
        ]
      }
    ]
  },
  'clase-audio': {
    breadcrumb: '1. La Clase › Audio Nativo',
    accent: 'clase',
    tag: 'Recurso Alternativo / Complementario',
    title: 'Audios nativos y Podcasts',
    lead: 'Mensajes de voz o podcasts explicativos grabados directamente desde la computadora en Moodle.',
    sections: [
      {
        heading: 'Cómo incorporarlos',
        bullets: [
          'Crear un Recurso Página.',
          'Usar el botón de micrófono del editor nativo de Moodle para grabar explicaciones breves sin salir de la plataforma.',
          'Respetar la misma recomendación máxima de 20 a 30 minutos.'
        ]
      }
    ]
  },
  'clase-pdf': {
    breadcrumb: '1. La Clase › Apoyo PDF',
    accent: 'clase',
    tag: 'Recurso Opcional',
    title: 'Diapositivas de Apoyo (PDF)',
    lead: 'Documento sintético descargable que acompaña la video-lección para consulta o repaso rápido.',
    sections: [
      {
        heading: 'Uso recomendado',
        bullets: [
          'Ideal para que el estudiante adulto repase conceptos clave sin volver a reproducir todo el video.',
          'No reemplaza la explicación audiovisual obligatoria.'
        ]
      }
    ]
  },
  'clase-ajustes': {
    breadcrumb: '1. La Clase › Ajustes Moodle',
    accent: 'clase',
    tag: 'Seguridad de Sesión y Accesibilidad',
    title: 'Ventana nueva y accesibilidad visual',
    lead: 'Dos ajustes rápidos que evitan fricciones técnicas frecuentes en estudiantes adultos.',
    sections: [
      {
        heading: 'Abrir en ventana nueva (obligatorio)',
        bullets: [
          'Ruta: Editar ajustes → Apariencia → Mostrar → "Abrir en ventana nueva".',
          'Impide que los cursantes cierren la sesión de Moodle por error al terminar de ver un video o documento externo.'
        ]
      },
      {
        heading: 'Imágenes "solo decorativas"',
        bullets: [
          'Marcar banners e imágenes de encabezado como "solo decorativas" en su descripción de accesibilidad.',
          'Optimiza la compatibilidad con lectores de pantalla y estándares de accesibilidad del aula.'
        ]
      }
    ]
  },
  'prac-depuracion': {
    breadcrumb: '3. La Práctica › Ajuste 1',
    accent: 'practica',
    tag: 'Higiene de Reactivos',
    title: 'Depuración de enunciados',
    lead: 'Eliminar identificadores numéricos fijos en títulos o enunciados antes de subir los reactivos a Moodle.',
    sections: [
      {
        heading: 'Qué borrar y por qué',
        bullets: [
          'Quitar etiquetas rígidas como "P1", "P2" o "Pregunta 1".',
          'Cuando Moodle aleatoriza las preguntas, un enunciado que dice "P1" en la posición 4 genera confusión innecesaria.'
        ]
      }
    ]
  },
  'prac-azar': {
    breadcrumb: '3. La Práctica › Ajuste 2',
    accent: 'practica',
    tag: 'Integridad Evaluativa',
    title: 'Comportamiento al azar (Anti-trampa)',
    lead: 'Activar la opción "Ordenar al azar" para preguntas y respuestas dentro del cuestionario.',
    sections: [
      {
        heading: 'Efecto práctico',
        bullets: [
          'Cada cursante recibe una secuencia distinta de preguntas y de opciones internas.',
          'Reduce la copia mecánica por letra ("en la 1 es la B") y promueve la lectura comprensiva en cada intento.'
        ]
      }
    ]
  },
  'prac-calificacion': {
    breadcrumb: '3. La Práctica › Ajuste 3',
    accent: 'practica',
    tag: 'Reglas de Entrenamiento',
    title: 'Calificación e intentos',
    lead: 'Parametrización orientada al entrenamiento formativo sin punitividad excesiva.',
    sections: [
      {
        heading: 'Valores sugeridos por el modelo',
        bullets: [
          'Nota mínima de aprobación: por ejemplo, 6 o 7 sobre 10.',
          'Intentos permitidos: sin límite o de 2 a 3 intentos para favorecer el repaso.',
          'Método de calificación: "Calificación más alta".'
        ]
      }
    ]
  },
  'prac-feedback': {
    breadcrumb: '3. La Práctica › Ajuste 4',
    accent: 'practica',
    tag: 'Aprendizaje Guiado',
    title: 'Retroalimentación inmediata',
    lead: 'El feedback pedagógico explícito convierte cada acierto o error en una micro-explicación.',
    sections: [
      {
        heading: 'Cómo diseñarla',
        bullets: [
          'Configurar mensajes ante acierto (refuerzo conceptual) y ante error (orientación hacia la clase o lectura correspondiente).',
          'Acompañar con un límite de tiempo adaptativo y la consigna académica completa en la descripción.'
        ]
      }
    ]
  },
  'aula-regla': {
    breadcrumb: 'Configuración General › Regla Crítica',
    accent: 'clase',
    tag: 'Advertencia de Implementación',
    title: 'Definir el formato al crear el aula',
    lead: 'La elección entre Secciones personalizadas y Formato de botones debe realizarse en el momento inicial.',
    sections: [
      {
        heading: 'Riesgo de cambiarlo después',
        bullets: [
          'Modificar el formato del curso una vez cargados los materiales puede causar pérdida de información o quiebres estructurales.',
          'Planificá la arquitectura de navegación antes de subir la primera video-lección o recurso Libro.'
        ]
      }
    ]
  }
};

// Guiones para la versión VIDEO (cada slide tiene texto y duración estimada en seg)
const VIDEO_SCRIPTS = [
  {
    durationSec: 30,
    text: 'Bienvenidos. Hoy recorremos de forma interactiva la Estructura Tripartita del Aula Virtual: el modelo instruccional estandarizado para organizar el aprendizaje en Moodle de manera predecible y secuencial. Veremos sus tres pilares —La Clase, La Lectura y La Práctica—, su fundamento andragógico, todos sus ajustes técnicos en Moodle y cómo se articula con el Examen Final Sumativo.'
  },
  {
    durationSec: 35,
    text: 'Este esquema exige que cada unidad temática se divida estrictamente en tres componentes consecutivos. Primero, La Clase, con video-lección narrada o audio nativo de hasta 20 a 30 minutos. Segundo, La Lectura, con bibliografía mediada. Y tercero, La Práctica, con actividades formativas autoguiadas. Puedo abrir cada tarjeta para profundizar en sus detalles.'
  },
  {
    durationSec: 45,
    text: '¿Por qué sostenemos siempre la misma secuencia? Por tres fundamentos andragógicos. Reduce la carga cognitiva, porque el adulto no gasta memoria de trabajo en descifrar la navegación. Ofrece predictibilidad ambiental, evitando cambios visuales drásticos. Y ayuda a mitigar el abandono, que en cursos autoadministrados suele rondar el 70%. Observen en el simulador ilustrativo cómo se distribuyen los hitos cuando fragmentamos el curso.'
  },
  {
    durationSec: 40,
    text: 'Este diagrama muestra el flujo instruccional completo de punta a punta. La unidad inicia, atraviesa La Clase, La Lectura y La Práctica, y ese mismo ciclo se repite en cada unidad temática del curso. Al final espera un hito de acceso con restricciones de aprobación cruzada que desbloquea recién el Examen Final Sumativo.'
  },
  {
    durationSec: 45,
    text: 'Entremos en el primer pilar: La Clase. Su elemento obligatorio es la video-lección narrada en .mp4 de 20 a 30 minutos máximo, grabada con apoyo visual, puntero y cámara web. También podemos usar audios nativos grabados con el micrófono de Moodle y diapositivas PDF opcionales. Miren en esta demo qué ocurre si no configuramos "Abrir en ventana nueva": el alumno puede cerrar su sesión de Moodle por error.'
  },
  {
    durationSec: 40,
    text: 'El segundo pilar es La Lectura, donde el estudiante profundiza a su propio ritmo. Aquí comparamos los cuatro formatos admitidos en Moodle. El recurso estrella es el Libro, porque permite importar capítulos desde Word conservando colores como rojo o celeste, tablas y estilos complejos que el editor nativo no replica. Cuando hay varios PDFs, los agrupamos en una Carpeta para mantener limpia la página principal.'
  },
  {
    durationSec: 50,
    text: 'El tercer pilar es La Práctica. No busca sancionar, sino entrenar al estudiante en la interfaz de Moodle para bajar la ansiedad antes del examen final. Tenemos dos modalidades en formato trivia gamificada mediante SCORM: Multiple Choice de 4 opciones o Verdadero/Falso, y Conectar Bloques entre concepto y significado. Probemos el mini-juego de asociación en pantalla.'
  },
  {
    durationSec: 45,
    text: 'Para que La Práctica cumpla su rol andragógico, aplicamos cuatro ajustes en Moodle: depurar enunciados quitando prefijos como P1, activar "Ordenar al azar", fijar nota mínima (6 o 7 sobre 10) con múltiples intentos y "Calificación más alta", y redactar retroalimentación inmediata. En este simulador vemos qué pasa al aleatorizar un intento con y sin numeración rígida.'
  },
  {
    durationSec: 30,
    text: 'Un paso técnico crítico ocurre antes de cargar cualquier contenido: definir el formato general del curso. Podemos elegir Secciones personalizadas, la vista vertical clásica, o Formato de botones, una navegación compacta por módulos. Es obligatorio fijarlo al crear el aula para evitar pérdida de información o quiebres estructurales.'
  },
  {
    durationSec: 45,
    text: 'Ahora veamos cómo se articula todo con el Examen Final Sumativo. La restricción de acceso mantiene un candado visual hasta que el estudiante alcance el porcentaje mínimo —por ejemplo, 60% o 70%— en cada práctica previa. Movamos los deslizadores del simulador para ver cómo responde el candado en tiempo real. Al desbloquearse, el examen ofrece banco aleatorizado y límite estricto de 45 a 50 minutos.'
  },
  {
    durationSec: 25,
    text: 'Para facilitar la implementación real en Moodle, esta matriz reúne todos los puntos de control filtrables por pilar. Cada docente puede tildar sus avances —el progreso se guarda localmente en el navegador— y verificar que el aula cumpla el estándar completo antes de abrir la cursada.'
  },
  {
    durationSec: 25,
    text: 'Con esto cerramos el recorrido por la Estructura Tripartita del Aula Virtual: orden predecible en La Clase, La Lectura y La Práctica, ajustes técnicos precisos en Moodle y una transición segura hacia la evaluación final. Recuerden adjuntar siempre la consigna académica completa en cada actividad. ¡Muchas gracias!'
  }
];

// Quiz interactivo para la versión AULA (slide 12) y demos
const AULA_QUIZ_ITEMS = [
  {
    q: '¿Cuál es la duración máxima recomendada para la video-lección narrada o audio nativo en "1. La Clase"?',
    options: ['10 a 15 minutos', '20 a 30 minutos', '45 a 50 minutos', '60 minutos sin límite'],
    answer: 1,
    fbOk: 'Correcto. El estándar recomienda 20 a 30 minutos como máximo para sostener la atención del estudiante adulto.',
    fbErr: 'Revisá el pilar "1. La Clase": 45–50 min corresponde al Examen Final; la video-lección debe durar de 20 a 30 minutos máximo.'
  },
  {
    q: '¿Qué ventaja clave ofrece el Recurso Libro de Moodle al importar capítulos directamente desde Word?',
    options: [
      'Agrega un candado automático al Examen Final',
      'Ordena las preguntas de forma aleatoria',
      'Conserva colores de texto, tablas y estilos gráficos complejos',
      'Permite grabar podcasts desde el micrófono'
    ],
    answer: 2,
    fbOk: 'Exacto. La importación desde Word mantiene estilos, tablas y colores (como rojo o celeste) que el editor nativo de Moodle no configura de forma estándar.',
    fbErr: 'Recordá "2. La Lectura": el Recurso Libro destaca por conservar colores de texto, tablas estructuradas y estilos importados desde Word.'
  },
  {
    q: '¿Por qué es necesario borrar prefijos como "P1" o "Pregunta 1" en los cuestionarios formativos?',
    options: [
      'Para evitar confusiones cuando Moodle ordena las preguntas al azar',
      'Porque el formato SCORM rechaza los números',
      'Para reducir el tamaño de descarga del archivo PDF',
      'Para desactivar el límite de tiempo'
    ],
    answer: 0,
    fbOk: 'Bien hecho. Al activar "Ordenar al azar", los identificadores rígidos quedarían desordenados y confundirían al estudiante.',
    fbErr: 'Pensá en el ajuste anti-trampa: si Moodle aleatoriza las preguntas, un enunciado que empieza con "P1" puede aparecer cuarto y generar confusión.'
  },
  {
    q: '¿Cuándo debe definirse el formato general del aula (Secciones personalizadas o Formato de botones)?',
    options: [
      'Al finalizar la carga de todas las unidades',
      'Después del Examen Final Sumativo',
      'Al momento de crear el aula, antes de agregar contenidos',
      'Solo cuando se activa el candado de acceso'
    ],
    answer: 2,
    fbOk: 'Correcto. Definirlo al inicio evita pérdida de información o quiebres estructurales al modificar el curso.',
    fbErr: 'Es una regla crítica: el formato del curso debe elegirse al crear el aula, antes de cargar el primer recurso.'
  }
];

const CHECKLIST_ITEMS = [
  { id: 'ck1', group: 'General', text: 'Definir formato del curso (Secciones personalizadas o Botones) antes de subir contenidos.' },
  { id: 'ck2', group: 'La Clase', text: 'Incluir al menos 1 video-lección (.mp4) o audio nativo de 20 a 30 min máximo.' },
  { id: 'ck3', group: 'La Clase', text: 'Configurar URL / Video-Lección en Apariencia → Mostrar → "Abrir en ventana nueva".' },
  { id: 'ck4', group: 'La Clase', text: 'Marcar banners e imágenes de encabezado como "solo decorativas" (accesibilidad).' },
  { id: 'ck5', group: 'La Lectura', text: 'Publicar bibliografía mediada en Recurso Libro (importado desde Word) o SCORM/HTML.' },
  { id: 'ck6', group: 'La Lectura', text: 'Agrupar múltiples PDFs complementarios dentro de un Recurso Carpeta.' },
  { id: 'ck7', group: 'La Práctica', text: 'Crear trivia gamificada SCORM (MC 4 opciones / V-F o Conectar bloques).' },
  { id: 'ck8', group: 'La Práctica', text: 'Depurar enunciados eliminando numeración rígida ("P1", "Pregunta 1").' },
  { id: 'ck9', group: 'La Práctica', text: 'Activar "Ordenar al azar" en preguntas y opciones (anti-trampa).' },
  { id: 'ck10', group: 'La Práctica', text: 'Fijar nota mínima (6–7/10), intentos (2–3 o sin límite) y "Calificación más alta".' },
  { id: 'ck11', group: 'La Práctica', text: 'Configurar retroalimentación pedagógica inmediata ante acierto o error.' },
  { id: 'ck12', group: 'Examen Final', text: 'Activar Restricción de Acceso (candado visual) con umbral mínimo (60% o 70%).' },
  { id: 'ck13', group: 'Examen Final', text: 'Configurar banco aleatorizado, 45–50 min estrictos y paginación estructurada.' },
  { id: 'ck14', group: 'Examen Final', text: 'Adjuntar consigna académica explícita (duración, intentos y nota mínima).' }
];

const SLIDE_TITLES = [
  'Portada · Estructura Tripartita',
  'Visión General · Tres Pilares',
  'Fundamento Andragógico',
  'Flujo Instruccional Interactivo',
  'Pilar 1 · La Clase',
  'Pilar 2 · La Lectura',
  'Pilar 3 · La Práctica',
  'Ajustes de La Práctica + Simulador',
  'Configuración General del Aula',
  'Examen Final y Simulador de Candado',
  'Checklist Operativo en Moodle',
  'Cierre'
];

// =========================================================================
// BUILDER DE HTML
// =========================================================================
function buildHtml(mode) {
  const isVideo = mode === 'video';
  const totalSec = VIDEO_SCRIPTS.reduce((a, b) => a + b.durationSec, 0);
  const totalMinStr = `${Math.floor(totalSec / 60)}:${String(totalSec % 60).padStart(2, '0')}`;

  // Solo inyectar guiones en la versión video! En la versión aula NO existen en el archivo.
  const scriptDataBlock = isVideo
    ? `const VIDEO_SCRIPTS = ${JSON.stringify(VIDEO_SCRIPTS)};`
    : '';

  const slide12Content = isVideo
    ? `
      <div class="slide-header">
        <span class="kicker">11 · Cierre de Grabación</span>
        <span class="slide-num">12 / 12</span>
      </div>
      <div class="hero-split" style="align-items:center; margin-top:40px;">
        <div>
          <span class="badge badge-examen">Resumen Final · Video</span>
          <h2 class="h1-hero" style="font-size:74px; color:#fff; margin-top:14px;">Predecible para el alumno, sostenible para el docente</h2>
          <p class="lead" style="color:#cbd5e1; margin-top:26px;">Tres pilares consecutivos por unidad didáctica, parametrización precisa en Moodle y una transición guiada hacia el Examen Final Sumativo.</p>
          <div style="display:flex; gap:18px; margin-top:34px; flex-wrap:wrap;">
            <span class="chip-dark">Duración guión: ${totalMinStr} min</span>
            <span class="chip-dark">12 diapositivas · 1920×1080</span>
            <span class="chip-dark">Atajos: G (Guión) · H (Ocultar barra) · M (Índice)</span>
          </div>
        </div>
        <div class="dark-panel">
          <div class="kicker" style="color:#f59e0b; margin-bottom:18px;">Checklist Pre-Grabación</div>
          <div class="pre-rec-list">
            <div class="pre-rec-item"><span class="dot-amber"></span> Presioná <strong>H</strong> para ocultar la barra inferior al capturar pantalla.</div>
            <div class="pre-rec-item"><span class="dot-amber"></span> Presioná <strong>G</strong> si grabás con el guión en segundo monitor o a la vista.</div>
            <div class="pre-rec-item"><span class="dot-amber"></span> Usá el botón <strong>Animar recorrido</strong> (Slide 4) y los simuladores (Slides 5, 7, 8 y 10) para demostrar en vivo.</div>
            <div class="pre-rec-item"><span class="dot-amber"></span> Confirmá que toda consigna académica (tiempo, intentos, nota mínima) quede mencionada en voz alta.</div>
          </div>
        </div>
      </div>
    `
    : `
      <div class="slide-header">
        <span class="kicker">11 · Autoevaluación de Comprensión</span>
        <span class="slide-num">12 / 12</span>
      </div>
      <div class="two-col-wide" style="margin-top:0;">
        <div>
          <h2 class="h2-title" style="color:#fff;">Poné a prueba lo aprendido</h2>
          <p class="lead" style="color:#cbd5e1; margin-bottom:26px;">Trivia final con los mismos criterios de <em>La Práctica</em>: sin numeración rígida, orden al azar y retroalimentación inmediata.</p>
          <div id="aulaQuizBox" class="quiz-dark-box"></div>
        </div>
        <div class="dark-panel">
          <div class="kicker" style="color:#34d399; margin-bottom:14px;">Tu recorrido autónomo</div>
          <div class="stat-big" id="finalExplorePct" style="color:#fff; font-size:68px;">0%</div>
          <p style="font-size:20px; color:#cbd5e1; margin:0 0 22px 0;" id="finalExploreTxt">Explorá las tarjetas con el icono ↗ en cada diapositiva para profundizar.</p>
          <div class="progress-track-dark"><div class="progress-fill-green" id="finalExploreBar" style="width:0%"></div></div>
          <div style="margin-top:34px; border-top:1px solid rgba(255,255,255,0.14); padding-top:22px;">
            <div style="font-size:20px; color:#e5e7eb; font-weight:600; margin-bottom:10px;">Resultado de la trivia</div>
            <div id="aulaQuizScore" style="font-family:var(--font-mono); font-size:26px; color:#fbbf24;">0 / 4 respondidas</div>
          </div>
          <button class="btn-outline-light" style="margin-top:26px;" id="resetAulaQuizBtn">Mezclar y reintentar trivia</button>
        </div>
      </div>
    `;

  const videoControlsHtml = isVideo
    ? `
      <span class="ctrl-sep"></span>
      <span id="recTimer" class="ctrl-mono" title="Duración estimada de esta diapositiva">~0:30</span>
      <button id="scriptBtn" title="Mostrar/Ocultar Guión (G)">Guión [G]</button>
      <button id="hideChromeBtn" title="Modo captura limpia (H)">Limpiar [H]</button>
    `
    : `
      <span class="ctrl-sep"></span>
      <span id="exploreBadge" class="ctrl-mono" title="Fichas de profundización exploradas">0 / 12 fichas</span>
    `;

  const videoDrawerHtml = isVideo
    ? `
      <div class="script-drawer" id="scriptDrawer" aria-live="polite">
        <div class="script-drawer-head">
          <h4 id="scriptTitle">Guión · Slide 1</h4>
          <span id="scriptDur" class="script-dur">~30s</span>
        </div>
        <p id="scriptText"></p>
      </div>
    `
    : '';

  const pageTitle = isVideo
    ? 'Estructura Tripartita del Aula Virtual — Versión Video (con Guión)'
    : 'Estructura Tripartita del Aula Virtual — Versión Aula (Autoexplicable)';

  const modeBadge = isVideo
    ? `<span class="badge badge-examen" style="font-size:18px;">Versión Video · Con Guión (${totalMinStr} min)</span>`
    : `<span class="badge badge-practica" style="font-size:18px;">Versión Aula · Autoexplicable</span>`;

  const heroHint = isVideo
    ? `Incluye panel de guión (<strong>G</strong>), modo captura limpia (<strong>H</strong>) y simuladores en vivo.`
    : `Hacé clic en cualquier tarjeta, nodo o pestaña <strong>↗</strong> para abrir explicaciones detalladas y probar los simuladores.`;

  return `<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>${pageTitle}</title>
<style>
/* ===========================================
   FIXED 16:9 STAGE: MANDATORY BASE STYLES
   Include this ENTIRE file in every presentation.
   Slides are authored at 1920×1080 and scaled as a whole.
   =========================================== */

html,
body {
    width: 100%;
    height: 100%;
    margin: 0;
    overflow: hidden;
    background: var(--stage-bg, #0d1117);
}

.deck-viewport {
    position: fixed;
    inset: 0;
    overflow: hidden;
    background: var(--stage-bg, #0d1117);
}

.deck-stage {
    position: absolute;
    left: 0;
    top: 0;
    width: 1920px;
    height: 1080px;
    overflow: hidden;
    transform-origin: 0 0;
    background: var(--slide-bg, #f7f5f0);
}

.slide {
    position: absolute;
    inset: 0;
    width: 1920px;
    height: 1080px;
    overflow: hidden;
    display: block;
    visibility: hidden;
    opacity: 0;
    pointer-events: none;
    background: var(--slide-bg, #f7f5f0);
    transition: opacity 0.4s cubic-bezier(.22,.61,.36,1), visibility 0.4s ease;
}

.slide.active,
.slide.visible {
    visibility: visible;
    opacity: 1;
    pointer-events: auto;
    z-index: 1;
}

img, video, canvas, svg {
    max-width: 100%;
    max-height: 100%;
}

.deck-controls {
    position: fixed;
    left: 50%;
    bottom: 20px;
    transform: translateX(-50%);
    z-index: 1000;
}

@media print {
    html, body {
        width: 1920px;
        height: auto;
        overflow: visible;
        background: #fff;
    }
    .deck-viewport {
        position: static;
        overflow: visible;
        background: #fff;
    }
    .deck-stage {
        position: static;
        width: auto;
        height: auto;
        transform: none !important;
        background: none;
    }
    .slide {
        position: relative;
        display: block !important;
        visibility: visible !important;
        opacity: 1 !important;
        pointer-events: auto !important;
        width: 1920px;
        height: 1080px;
        break-after: page;
        page-break-after: always;
    }
    .slide:last-child {
        break-after: auto;
        page-break-after: auto;
    }
    .deck-controls, .script-drawer, .index-overlay, .chrome-restore-btn {
        display: none !important;
    }
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.15s !important;
    }
}

/* ===========================================
   DESIGN SYSTEM · EDITORIAL ACADÉMICO (ZERO-CDN)
   =========================================== */
:root {
    --stage-bg: #0c1016;
    --slide-bg: #f7f5f0;
    --ink: #171b23;
    --ink-muted: #4b5563;
    --surface: #ffffff;
    --surface-alt: #f0ede5;
    --border: #ddd7cb;

    --c-clase: #c84b29;
    --c-clase-bg: #fdf1ed;
    --c-lectura: #214db0;
    --c-lectura-bg: #edf2fc;
    --c-practica: #177245;
    --c-practica-bg: #ebf6f0;
    --c-examen: #b86e00;
    --c-examen-bg: #fdf5e4;
    --c-neutral: #334155;
    --c-neutral-bg: #eef0f4;

    --font-display: Georgia, 'Palatino Linotype', 'Book Antiqua', serif;
    --font-sans: 'Segoe UI', system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
    --font-mono: 'Cascadia Code', Consolas, 'Courier New', monospace;
}

* { box-sizing: border-box; }

.slide {
    font-family: var(--font-sans);
    color: var(--ink);
    padding: 68px 96px 76px 96px;
}

.slide-light {
    background-color: var(--slide-bg);
    background-image:
        linear-gradient(to right, rgba(23, 27, 35, 0.032) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(23, 27, 35, 0.032) 1px, transparent 1px);
    background-size: 64px 64px;
}

.slide-dark {
    background-color: #131720;
    color: #f7f5f0;
    background-image:
        radial-gradient(circle at 86% 18%, rgba(200, 75, 41, 0.18), transparent 42%),
        radial-gradient(circle at 12% 88%, rgba(33, 77, 176, 0.22), transparent 46%);
}

/* Stagger reveal on active slide */
.slide .anim {
    opacity: 0;
    transform: translateY(18px);
    transition: opacity 0.5s cubic-bezier(.22,.61,.36,1), transform 0.5s cubic-bezier(.22,.61,.36,1);
}
.slide.active .anim { opacity: 1; transform: translateY(0); }
.slide.active .d1 { transition-delay: 0.06s; }
.slide.active .d2 { transition-delay: 0.14s; }
.slide.active .d3 { transition-delay: 0.22s; }
.slide.active .d4 { transition-delay: 0.30s; }
.slide.active .d5 { transition-delay: 0.38s; }

/* Progress hairline at top of stage */
.stage-progress {
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 6px;
    background: rgba(23, 27, 35, 0.08);
    z-index: 40;
}
.stage-progress-fill {
    height: 100%;
    width: 8.33%;
    background: linear-gradient(90deg, var(--c-clase), var(--c-lectura), var(--c-practica));
    transition: width 0.45s cubic-bezier(.22,.61,.36,1);
}

/* Header */
.slide-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 30px;
    padding-bottom: 16px;
    border-bottom: 2px solid var(--border);
}
.slide-dark .slide-header { border-bottom-color: rgba(255,255,255,0.14); }
.kicker {
    font-family: var(--font-mono);
    font-size: 18px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--ink-muted);
}
.slide-dark .kicker { color: #94a3b8; }
.slide-num {
    font-family: var(--font-mono);
    font-size: 19px;
    font-variant-numeric: tabular-nums;
    color: var(--ink-muted);
}
.slide-dark .slide-num { color: #cbd5e1; }

/* Typography */
h1, h2, h3 { font-family: var(--font-display); margin: 0; line-height: 1.12; }
.h1-hero { font-size: 86px; font-weight: 700; letter-spacing: -0.02em; }
.h2-title { font-size: 50px; font-weight: 700; margin-bottom: 10px; letter-spacing: -0.015em; }
.lead { font-size: 25px; line-height: 1.42; color: var(--ink-muted); margin: 0 0 28px 0; max-width: 1480px; }
.tabular { font-variant-numeric: tabular-nums; }

/* Layout helpers */
.grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 30px; }
.grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 32px; }
.grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 22px; }
.hero-split { display: grid; grid-template-columns: 1.18fr 0.82fr; gap: 64px; align-items: center; }
.two-col-wide { display: grid; grid-template-columns: 1.25fr 0.75fr; gap: 36px; align-items: start; }

/* Badges */
.badge {
    display: inline-flex; align-items: center; gap: 8px;
    font-family: var(--font-mono); font-size: 16px; font-weight: 700;
    padding: 6px 14px; border-radius: 999px;
    text-transform: uppercase; letter-spacing: 0.05em;
}
.badge-clase { background: var(--c-clase-bg); color: var(--c-clase); }
.badge-lectura { background: var(--c-lectura-bg); color: var(--c-lectura); }
.badge-practica { background: var(--c-practica-bg); color: var(--c-practica); }
.badge-examen { background: var(--c-examen-bg); color: var(--c-examen); }
.badge-neutral { background: var(--c-neutral-bg); color: var(--c-neutral); }

.mono-tag {
    font-family: var(--font-mono); font-size: 18px;
    background: #eae6dc; color: var(--ink);
    padding: 3px 10px; border-radius: 6px;
}

/* Cards & Interactive Drilldown Affordance */
.card {
    background: var(--surface);
    border: 2px solid var(--border);
    border-radius: 20px;
    padding: 30px;
    box-shadow: 0 10px 28px rgba(23, 27, 35, 0.045);
    position: relative;
    transition: transform 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease;
}
.card-title { font-family: var(--font-display); font-size: 29px; font-weight: 700; margin: 12px 0 10px 0; color: var(--ink); }
.card p, .card li { font-size: 20px; line-height: 1.45; color: var(--ink-muted); margin: 0; }
.card ul { margin: 12px 0 0 0; padding-left: 22px; }
.card li { margin-bottom: 8px; }

.border-clase { border-top: 7px solid var(--c-clase); }
.border-lectura { border-top: 7px solid var(--c-lectura); }
.border-practica { border-top: 7px solid var(--c-practica); }
.border-examen { border-top: 7px solid var(--c-examen); }
.border-ink { border-top: 7px solid var(--ink); }

.drillable {
    cursor: pointer;
    text-align: left;
}
.drillable:hover, .drillable:focus-visible {
    transform: translateY(-4px);
    box-shadow: 0 18px 36px rgba(23, 27, 35, 0.11);
    border-color: #9ca3af;
    outline: none;
}
.drill-chip {
    display: inline-flex; align-items: center; gap: 6px;
    margin-top: 16px;
    font-family: var(--font-mono); font-size: 15px; font-weight: 700;
    color: var(--c-lectura);
    letter-spacing: 0.03em;
}
.drillable.explored .drill-chip::after {
    content: ' · Visto ✓';
    color: var(--c-practica);
}

/* KPI & Dashboard Blocks */
.kpi-strip { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; margin-bottom: 26px; }
.kpi-card {
    background: var(--surface); border: 2px solid var(--border); border-radius: 18px;
    padding: 24px 28px; cursor: pointer;
    transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
}
.kpi-card:hover { transform: translateY(-3px); box-shadow: 0 14px 26px rgba(23,27,35,0.09); border-color: #94a3b8; }
.kpi-label { font-family: var(--font-mono); font-size: 15px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: var(--ink-muted); }
.stat-big { font-family: var(--font-display); font-size: 60px; font-weight: 700; line-height: 1.05; margin: 8px 0; font-variant-numeric: tabular-nums; }
.kpi-sub { font-size: 18px; color: var(--ink-muted); line-height: 1.35; }

/* Buttons & Segmented Tabs */
.btn-primary, .btn-secondary, .tab-btn, .btn-outline-light {
    font-family: var(--font-sans); font-size: 18px; font-weight: 700;
    border-radius: 999px; padding: 12px 24px; cursor: pointer;
    border: 2px solid transparent; transition: all 0.2s ease;
}
.btn-primary { background: var(--ink); color: #fff; }
.btn-primary:hover { background: var(--c-clase); transform: translateY(-1px); }
.btn-secondary { background: var(--surface); color: var(--ink); border-color: var(--border); }
.btn-secondary:hover { border-color: var(--ink); }
.btn-outline-light { background: rgba(255,255,255,0.08); color: #fff; border-color: rgba(255,255,255,0.28); }
.btn-outline-light:hover { background: rgba(255,255,255,0.18); }

.tabs-bar {
    display: inline-flex; gap: 8px;
    background: var(--surface-alt); border: 2px solid var(--border);
    padding: 6px; border-radius: 999px; margin-bottom: 24px;
}
.tab-btn { background: transparent; color: var(--ink-muted); padding: 10px 22px; font-size: 18px; }
.tab-btn.active { background: var(--surface); color: var(--ink); box-shadow: 0 4px 12px rgba(0,0,0,0.08); }

/* Slide 1 SVG Orbit */
.orbit-pulse { animation: pulseGlow 3.2s ease-in-out infinite; transform-origin: center; }
@keyframes pulseGlow {
    0%, 100% { opacity: 0.72; }
    50% { opacity: 1; }
}
.orbit-node { cursor: pointer; transition: transform 0.25s ease; }
.orbit-node:hover circle.node-bg { stroke-width: 5; }
.dash-flow { stroke-dasharray: 10 8; animation: dashMove 2.4s linear infinite; }
@keyframes dashMove { to { stroke-dashoffset: -36; } }

/* Slide 4 Flow Nodes */
.flow-svg-node { cursor: pointer; transition: filter 0.2s ease; }
.flow-svg-node:hover rect.fbox { stroke-width: 4; }
.flow-svg-node.step-highlight rect.fbox { filter: drop-shadow(0 0 14px rgba(200,75,41,0.55)); stroke-width: 5; }
.flow-line { stroke: #94a3b8; stroke-width: 4; fill: none; }
.flow-line-active { stroke: var(--c-clase); stroke-dasharray: 14 8; animation: dashMove 1.4s linear infinite; }

/* Slide 5 Demo Window */
.demo-browser {
    background: var(--surface); border: 2px solid var(--border); border-radius: 16px;
    overflow: hidden; box-shadow: 0 10px 24px rgba(0,0,0,0.06);
}
.demo-browser-bar {
    background: #ece8de; padding: 10px 16px; display: flex; align-items: center; gap: 10px;
    font-family: var(--font-mono); font-size: 15px; color: var(--ink-muted);
}
.win-dot { width: 12px; height: 12px; border-radius: 50%; display: inline-block; background: #cbd5e1; }
.demo-browser-body { padding: 22px 26px; min-height: 156px; font-size: 19px; line-height: 1.45; }

/* Slide 6 Word vs Native Mockup */
.doc-preview {
    background: #fff; border: 2px solid var(--border); border-radius: 14px; padding: 20px 24px;
    font-size: 17px; line-height: 1.45;
}
.mini-table { width: 100%; border-collapse: collapse; margin-top: 12px; font-size: 16px; }
.mini-table th, .mini-table td { border: 1px solid #cbd5e1; padding: 8px 12px; text-align: left; }
.mini-table th { background: #e8eefc; color: #1e3a8a; }

/* Slide 7 Conectar Bloques Game */
.match-grid { display: grid; grid-template-columns: 1fr 1.25fr; gap: 28px; margin-top: 18px; }
.match-col { display: flex; flex-direction: column; gap: 14px; }
.match-btn {
    background: var(--surface); border: 2px solid var(--border); border-radius: 14px;
    padding: 16px 20px; font-size: 19px; font-weight: 600; color: var(--ink);
    cursor: pointer; text-align: left; transition: all 0.2s ease;
}
.match-btn:hover { border-color: var(--c-practica); }
.match-btn.selected { border-color: var(--c-lectura); background: var(--c-lectura-bg); box-shadow: 0 0 0 3px rgba(33,77,176,0.18); }
.match-btn.matched { border-color: var(--c-practica); background: var(--c-practica-bg); color: var(--c-practica); cursor: default; }
.match-btn.wrong { border-color: var(--c-clase); background: var(--c-clase-bg); animation: shakeX 0.35s ease; }
@keyframes shakeX {
    0%, 100% { transform: translateX(0); }
    25% { transform: translateX(-6px); }
    75% { transform: translateX(6px); }
}

/* Slide 8 Anti-trampa Simulator */
.sim-q-list { display: flex; flex-direction: column; gap: 14px; margin-top: 14px; }
.sim-q-card {
    background: var(--surface); border: 2px solid var(--border); border-radius: 14px;
    padding: 16px 20px; transition: transform 0.25s ease, border-color 0.25s ease;
}
.sim-q-title { font-weight: 700; font-size: 19px; margin-bottom: 10px; color: var(--ink); }
.sim-opts { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
.sim-opt {
    background: #f5f3ee; border: 1.5px solid #d6d1c6; border-radius: 10px;
    padding: 8px 12px; font-size: 17px; cursor: pointer; text-align: left; color: var(--ink);
}
.sim-opt.correct { background: var(--c-practica-bg); border-color: var(--c-practica); color: var(--c-practica); font-weight: 700; }
.sim-opt.incorrect { background: var(--c-clase-bg); border-color: var(--c-clase); color: var(--c-clase); }
.sim-fb { font-size: 16px; margin-top: 8px; color: var(--ink-muted); font-weight: 500; }

/* Slide 9 Moodle Format Mockup */
.moodle-mock {
    background: #fff; border: 2px solid var(--border); border-radius: 18px; padding: 26px;
    box-shadow: 0 12px 30px rgba(0,0,0,0.05);
}
.sec-row {
    border: 1.5px solid #d7d2c8; border-radius: 12px; padding: 14px 18px; margin-bottom: 12px;
    background: #faf9f6; display: flex; justify-content: space-between; align-items: center;
}
.btn-grid-mock { display: flex; gap: 14px; margin-bottom: 18px; }
.moodle-pill {
    flex: 1; padding: 18px; border-radius: 12px; font-weight: 700; font-size: 19px;
    text-align: center; background: #e8eefc; color: var(--c-lectura); border: 2px solid #c5d4f5;
    cursor: pointer;
}
.moodle-pill.active { background: var(--c-lectura); color: #fff; border-color: var(--c-lectura); }

/* Slide 10 Lock Simulator */
.slider-row { margin-bottom: 18px; }
.slider-head { display: flex; justify-content: space-between; align-items: center; font-size: 20px; font-weight: 600; margin-bottom: 8px; }
.slider-row input[type="range"] { width: 100%; height: 12px; accent-color: var(--c-lectura); cursor: pointer; }
.bullet-bar { position: relative; height: 16px; background: #e5e2d9; border-radius: 999px; overflow: visible; margin-top: 6px; }
.bullet-fill { height: 100%; border-radius: 999px; transition: width 0.25s ease, background 0.25s ease; }
.bullet-target { position: absolute; top: -5px; bottom: -5px; width: 4px; background: var(--ink); border-radius: 2px; transition: left 0.25s ease; }

/* Slide 11 Checklist */
.check-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px 22px; margin-top: 16px; }
.check-item {
    display: flex; align-items: flex-start; gap: 14px;
    background: var(--surface); border: 2px solid var(--border); border-radius: 12px;
    padding: 13px 16px; cursor: pointer; transition: background 0.2s ease, border-color 0.2s ease;
    font-size: 18px; line-height: 1.35;
}
.check-item.done { background: var(--c-practica-bg); border-color: #9ad1b3; }
.check-item input { width: 22px; height: 22px; accent-color: var(--c-practica); margin-top: 2px; cursor: pointer; flex-shrink: 0; }

/* Dark slide components */
.chip-dark {
    font-family: var(--font-mono); font-size: 17px;
    padding: 10px 18px; border-radius: 999px;
    background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.2); color: #e2e8f0;
}
.dark-panel {
    background: rgba(255,255,255,0.06); border: 1.5px solid rgba(255,255,255,0.16);
    border-radius: 22px; padding: 34px;
}
.pre-rec-list { display: flex; flex-direction: column; gap: 20px; }
.pre-rec-item { font-size: 21px; line-height: 1.45; color: #e2e8f0; display: flex; gap: 14px; align-items: flex-start; }
.dot-amber { width: 12px; height: 12px; border-radius: 50%; background: #f59e0b; margin-top: 9px; flex-shrink: 0; }
.progress-track-dark { width: 100%; height: 14px; background: rgba(255,255,255,0.14); border-radius: 999px; overflow: hidden; }
.progress-fill-green { height: 100%; background: #34d399; transition: width 0.35s ease; }

/* Aula Quiz */
.quiz-dark-box { background: rgba(255,255,255,0.06); border: 1.5px solid rgba(255,255,255,0.16); border-radius: 22px; padding: 30px; }
.aq-opt {
    width: 100%; text-align: left; padding: 15px 20px; margin-bottom: 12px;
    border-radius: 12px; font-size: 20px; cursor: pointer;
    background: rgba(255,255,255,0.07); color: #f8fafc; border: 2px solid rgba(255,255,255,0.16);
    transition: all 0.2s ease;
}
.aq-opt:hover { background: rgba(255,255,255,0.14); border-color: rgba(255,255,255,0.35); }
.aq-opt.ok { background: rgba(23,114,69,0.45); border-color: #34d399; }
.aq-opt.err { background: rgba(200,75,41,0.38); border-color: #fb7185; }

/* ===========================================
   INTERNAL DRILLDOWN MODAL (INSIDE 1920x1080 STAGE)
   =========================================== */
.drill-backdrop {
    position: absolute; inset: 0; z-index: 80;
    background: rgba(12, 16, 22, 0.56);
    backdrop-filter: blur(8px);
    display: flex; align-items: center; justify-content: center;
    opacity: 0; pointer-events: none;
    transition: opacity 0.28s ease;
}
.drill-backdrop.open { opacity: 1; pointer-events: auto; }
.drill-modal {
    width: 1180px; max-height: 860px; overflow-y: auto;
    background: #fcfbf7; color: var(--ink);
    border-radius: 24px; border: 2px solid var(--border);
    box-shadow: 0 30px 90px rgba(0, 0, 0, 0.35);
    padding: 46px 56px;
    transform: translateY(24px) scale(0.97);
    transition: transform 0.3s cubic-bezier(.22,.61,.36,1);
}
.drill-backdrop.open .drill-modal { transform: translateY(0) scale(1); }
.drill-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 24px; margin-bottom: 18px; }
.drill-breadcrumb { font-family: var(--font-mono); font-size: 16px; color: var(--ink-muted); margin-bottom: 10px; }
.drill-close {
    background: #ece8de; border: none; border-radius: 999px;
    width: 52px; height: 52px; font-size: 28px; cursor: pointer; color: var(--ink);
    display: flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.drill-close:hover { background: #ded8c9; }
.drill-section { margin-top: 24px; padding-top: 20px; border-top: 1.5px solid #e5e0d5; }
.drill-section h4 { font-family: var(--font-mono); font-size: 17px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--ink-muted); margin: 0 0 12px 0; }
.drill-section ul { margin: 0; padding-left: 24px; }
.drill-section li { font-size: 22px; line-height: 1.48; margin-bottom: 10px; color: var(--ink); }

/* ===========================================
   EXTERNAL CHROME (CONTROLS, INDEX, SCRIPT)
   =========================================== */
.deck-controls {
    display: flex; align-items: center; gap: 10px;
    background: rgba(16, 20, 28, 0.9);
    backdrop-filter: blur(10px);
    padding: 9px 16px; border-radius: 999px;
    border: 1px solid rgba(255,255,255,0.16);
    color: #fff; font-family: var(--font-sans); font-size: 14px;
    transition: opacity 0.25s ease, transform 0.25s ease;
}
.deck-controls.hidden-chrome { opacity: 0; pointer-events: none; transform: translateX(-50%) translateY(20px); }
.deck-controls button {
    background: rgba(255,255,255,0.1); color: #fff; border: none;
    border-radius: 999px; padding: 7px 14px; cursor: pointer;
    font-family: inherit; font-weight: 600; font-size: 13px;
}
.deck-controls button:hover { background: rgba(255,255,255,0.22); }
.deck-controls button.active-btn { background: var(--c-clase); }
.ctrl-mono { font-family: var(--font-mono); font-size: 13px; font-variant-numeric: tabular-nums; padding: 0 6px; color: #cbd5e1; }
.ctrl-sep { width: 1px; height: 18px; background: rgba(255,255,255,0.2); }

.chrome-restore-btn {
    position: fixed; right: 16px; bottom: 16px; z-index: 1005;
    background: rgba(16,20,28,0.65); color: #fff; border: 1px solid rgba(255,255,255,0.2);
    border-radius: 999px; padding: 6px 14px; font-size: 12px; cursor: pointer;
    display: none; font-family: var(--font-sans);
}
.chrome-restore-btn.show { display: block; }

.index-overlay {
    position: fixed; inset: 0; z-index: 1010;
    background: rgba(12, 16, 22, 0.88); backdrop-filter: blur(8px);
    display: none; align-items: center; justify-content: center; padding: 24px;
    font-family: var(--font-sans);
}
.index-overlay.open { display: flex; }
.index-panel {
    width: min(920px, 100%); max-height: 84vh; overflow-y: auto;
    background: #171c26; border: 1px solid rgba(255,255,255,0.16);
    border-radius: 18px; padding: 26px; color: #f8fafc;
}
.index-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 12px; margin-top: 16px; }
.index-card {
    background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.12);
    border-radius: 12px; padding: 14px 16px; cursor: pointer; text-align: left; color: #f1f5f9;
}
.index-card:hover { background: rgba(255,255,255,0.14); }
.index-card.current { border-color: var(--c-clase); background: rgba(200,75,41,0.2); }

.script-drawer {
    position: fixed; right: 24px; bottom: 80px; width: 460px; max-width: calc(100vw - 48px);
    max-height: 54vh; overflow-y: auto;
    background: rgba(16, 20, 28, 0.96); backdrop-filter: blur(12px);
    color: #f3f4f6; border: 1px solid rgba(255,255,255,0.18);
    border-radius: 16px; padding: 20px 24px; z-index: 1002;
    font-family: var(--font-sans); box-shadow: 0 24px 60px rgba(0,0,0,0.45);
    display: none;
}
.script-drawer.open { display: block; }
.script-drawer-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
.script-drawer h4 { margin: 0; font-family: var(--font-mono); font-size: 13px; text-transform: uppercase; letter-spacing: 0.08em; color: #f59e0b; }
.script-dur { font-family: var(--font-mono); font-size: 12px; color: #94a3b8; }
.script-drawer p { margin: 0; font-size: 15px; line-height: 1.62; color: #e5e7eb; }
</style>
</head>
<body>

<div class="deck-viewport">
  <div class="deck-stage" id="deckStage">
    <div class="stage-progress"><div class="stage-progress-fill" id="stageProgressFill"></div></div>

    <!-- SLIDE 1: PORTADA -->
    <section class="slide slide-dark active">
      <div class="slide-header">
        <span class="kicker">Modelo Instruccional · Moodle</span>
        <span class="slide-num">01 / 12</span>
      </div>
      <div class="hero-split" style="margin-top: 28px;">
        <div>
          <div class="anim d1">${modeBadge}</div>
          <h1 class="h1-hero anim d2" style="margin-top: 20px; color:#fff;">Estructura Tripartita del Aula Virtual</h1>
          <p class="lead anim d3" style="color:#cbd5e1; margin-top: 24px;">Estándar pedagógico y técnico para organizar cada unidad didáctica en Moodle de forma predecible y secuencial: <strong style="color:#ff8a6b;">La Clase</strong> → <strong style="color:#7da6ff;">La Lectura</strong> → <strong style="color:#4ade80;">La Práctica</strong>.</p>
          <p class="anim d4" style="font-size:20px; color:#94a3b8; margin:0 0 32px 0;">${heroHint}</p>
          <div class="anim d5" style="display:flex; gap:16px; align-items:center;">
            <button class="btn-primary" style="background:var(--c-clase); font-size:21px; padding:16px 32px;" id="startBtn">Comenzar recorrido →</button>
            <button class="btn-outline-light" style="font-size:19px;" id="openIndexHeroBtn">Ver índice [M]</button>
          </div>
        </div>
        <div class="anim d3" style="display:flex; justify-content:center;">
          <!-- SVG Tríada Interactiva -->
          <svg viewBox="0 0 560 540" width="560" height="540" role="img" aria-label="Diagrama orbital interactivo de la estructura tripartita">
            <circle cx="280" cy="270" r="190" fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="2" />
            <circle cx="280" cy="270" r="190" fill="none" stroke="rgba(255,255,255,0.28)" stroke-width="3" class="dash-flow" />
            <circle cx="280" cy="270" r="78" fill="rgba(255,255,255,0.06)" stroke="rgba(255,255,255,0.25)" stroke-width="2" class="orbit-pulse" />
            <text x="280" y="264" text-anchor="middle" fill="#fff" font-family="Georgia,serif" font-size="24" font-weight="700">Unidad</text>
            <text x="280" y="294" text-anchor="middle" fill="#94a3b8" font-family="Consolas,monospace" font-size="15">MOODLE</text>

            <g class="orbit-node" data-jump="4">
              <circle class="node-bg" cx="280" cy="80" r="64" fill="#2a1914" stroke="#e06544" stroke-width="3" />
              <text x="280" y="74" text-anchor="middle" fill="#ff9d82" font-family="Consolas,monospace" font-size="14" font-weight="700">01</text>
              <text x="280" y="98" text-anchor="middle" fill="#fff" font-family="Segoe UI,sans-serif" font-size="19" font-weight="700">La Clase</text>
            </g>
            <g class="orbit-node" data-jump="5">
              <circle class="node-bg" cx="445" cy="365" r="64" fill="#141e33" stroke="#4f7ee8" stroke-width="3" />
              <text x="445" y="359" text-anchor="middle" fill="#93b4ff" font-family="Consolas,monospace" font-size="14" font-weight="700">02</text>
              <text x="445" y="383" text-anchor="middle" fill="#fff" font-family="Segoe UI,sans-serif" font-size="19" font-weight="700">La Lectura</text>
            </g>
            <g class="orbit-node" data-jump="6">
              <circle class="node-bg" cx="115" cy="365" r="64" fill="#12291e" stroke="#2fb373" stroke-width="3" />
              <text x="115" y="359" text-anchor="middle" fill="#6ee7a8" font-family="Consolas,monospace" font-size="14" font-weight="700">03</text>
              <text x="115" y="383" text-anchor="middle" fill="#fff" font-family="Segoe UI,sans-serif" font-size="19" font-weight="700">La Práctica</text>
            </g>
            <text x="280" y="512" text-anchor="middle" fill="#94a3b8" font-family="Consolas,monospace" font-size="14">Clic en cada nodo para ir al pilar</text>
          </svg>
        </div>
      </div>
    </section>

    <!-- SLIDE 2: VISIÓN GENERAL -->
    <section class="slide slide-light">
      <div class="slide-header">
        <span class="kicker">01 · Visión General</span>
        <span class="slide-num">02 / 12</span>
      </div>
      <h2 class="h2-title anim d1">Tres componentes consecutivos por unidad</h2>
      <p class="lead anim d2">Cada módulo o sección temática en Moodle se divide estrictamente en la misma secuencia. Hacé clic en cada pilar para abrir su ficha técnica.</p>
      <div class="grid-3 anim d3">
        <button class="card border-clase drillable" data-drill="pilar-clase">
          <span class="badge badge-clase">1. La Clase</span>
          <div class="card-title">Dimensión Audiovisual</div>
          <p>Presentación del tema a cargo del docente mediante recursos multimedia.</p>
          <ul>
            <li>Video-lección narrada (<strong>.mp4</strong>)</li>
            <li>Audios nativos / podcasts</li>
            <li>Máximo recomendado: <strong>20–30 min</strong></li>
          </ul>
          <span class="drill-chip">Profundizar ↗</span>
        </button>
        <button class="card border-lectura drillable" data-drill="pilar-lectura">
          <span class="badge badge-lectura">2. La Lectura</span>
          <div class="card-title">Dimensión de Profundización</div>
          <p>Bibliografía mediada y seleccionada para el entorno virtual.</p>
          <ul>
            <li><strong>Recurso Libro</strong> importado de Word</li>
            <li>Carpeta de PDFs descargables</li>
            <li>SCORM / HTML incrustado y enlaces</li>
          </ul>
          <span class="drill-chip">Profundizar ↗</span>
        </button>
        <button class="card border-practica drillable" data-drill="pilar-practica">
          <span class="badge badge-practica">3. La Práctica</span>
          <div class="card-title">Aplicación y Autoevaluación</div>
          <p>Cierre formativo autoguiado y entrenamiento previo al examen final.</p>
          <ul>
            <li>Trivia SCORM: <strong>MC (4 opc.) / V-F</strong></li>
            <li>Trivia SCORM: <strong>Conectar bloques</strong></li>
            <li>Feedback inmediato ante acierto/error</li>
          </ul>
          <span class="drill-chip">Profundizar ↗</span>
        </button>
      </div>
      <!-- Secuencia visual SVG -->
      <div class="anim d4" style="margin-top:34px; background:var(--surface); border:2px solid var(--border); border-radius:18px; padding:18px 34px;">
        <svg viewBox="0 0 1600 84" width="100%" height="84" aria-label="Secuencia obligatoria de la unidad">
          <rect x="0" y="16" width="380" height="52" rx="26" fill="#fdf1ed" stroke="#c84b29" stroke-width="2.5"/>
          <text x="190" y="49" text-anchor="middle" fill="#c84b29" font-family="Consolas,monospace" font-size="20" font-weight="700">1. LA CLASE · 20–30 min</text>
          <path d="M396 42 L540 42" stroke="#94a3b8" stroke-width="4" class="dash-flow"/>
          <polygon points="540,32 560,42 540,52" fill="#94a3b8"/>

          <rect x="576" y="16" width="420" height="52" rx="26" fill="#edf2fc" stroke="#214db0" stroke-width="2.5"/>
          <text x="786" y="49" text-anchor="middle" fill="#214db0" font-family="Consolas,monospace" font-size="20" font-weight="700">2. LA LECTURA · Ritmo propio</text>
          <path d="M1012 42 L1156 42" stroke="#94a3b8" stroke-width="4" class="dash-flow"/>
          <polygon points="1156,32 1176,42 1156,52" fill="#94a3b8"/>

          <rect x="1192" y="16" width="408" height="52" rx="26" fill="#ebf6f0" stroke="#177245" stroke-width="2.5"/>
          <text x="1396" y="49" text-anchor="middle" fill="#177245" font-family="Consolas,monospace" font-size="20" font-weight="700">3. LA PRÁCTICA · Formativa</text>
        </svg>
      </div>
    </section>

    <!-- SLIDE 3: PROPÓSITO PEDAGÓGICO Y ANDRAGÓGICO -->
    <section class="slide slide-light">
      <div class="slide-header">
        <span class="kicker">02 · Fundamento Andragógico</span>
        <span class="slide-num">03 / 12</span>
      </div>
      <h2 class="h2-title anim d1">Propósito Pedagógico y Andragógico</h2>
      <p class="lead anim d2">Cifra de referencia del modelo y esquema ilustrativo del efecto de fragmentar el aprendizaje en hitos parciales.</p>

      <div class="kpi-strip anim d3">
        <div class="kpi-card drillable" data-drill="fund-carga">
          <div class="kpi-label">01 · Carga cognitiva</div>
          <div class="stat-big" style="color:var(--c-lectura);">1 patrón</div>
          <div class="kpi-sub">Misma secuencia fija en cada unidad. <strong>Ver detalle ↗</strong></div>
        </div>
        <div class="kpi-card drillable" data-drill="fund-predictibilidad">
          <div class="kpi-label">02 · Predictibilidad</div>
          <div class="stat-big" style="color:var(--c-clase);">0 sorpresas</div>
          <div class="kpi-sub">Sin cambios visuales drásticos ni improvisación. <strong>Ver detalle ↗</strong></div>
        </div>
        <div class="kpi-card drillable" data-drill="fund-abandono">
          <div class="kpi-label">03 · Deserción citada</div>
          <div class="stat-big" style="color:var(--c-practica);">~70%</div>
          <div class="kpi-sub">En cursos autoadministrados sin hitos. <strong>Ver detalle ↗</strong></div>
        </div>
      </div>

      <!-- Visualización SVG interactiva (etiquetada honestamente como esquema ilustrativo) -->
      <div class="card anim d4" style="padding:26px 34px;">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:20px; flex-wrap:wrap; margin-bottom:14px;">
          <div>
            <span class="badge badge-neutral" style="margin-bottom:6px;">Esquema ilustrativo · no son métricas reales</span>
            <div style="font-family:var(--font-display); font-size:26px; font-weight:700;">Distribución de carga de estudio a lo largo de 4 unidades</div>
          </div>
          <div class="tabs-bar" style="margin-bottom:0;">
            <button class="tab-btn active" id="modeTripartitaBtn">Con hitos tripartitos</button>
            <button class="tab-btn" id="modeAcumuladaBtn">Sin estructura (acumulada)</button>
          </div>
        </div>
        <svg id="loadChartSvg" viewBox="0 0 1560 220" width="100%" height="220" role="img" aria-label="Comparación ilustrativa de distribución de carga por unidad"></svg>
        <div id="loadChartCaption" style="font-size:19px; color:var(--ink-muted); margin-top:8px;">
          Los hitos de autoevaluación parcial reparten el esfuerzo unidad a unidad y evitan la acumulación masiva al final del curso.
        </div>
      </div>
    </section>

    <!-- SLIDE 4: FLUJO INSTRUCCIONAL INTERACTIVO -->
    <section class="slide slide-light">
      <div class="slide-header">
        <span class="kicker">03 · Flujo Instruccional</span>
        <span class="slide-num">04 / 12</span>
      </div>
      <div style="display:flex; justify-content:space-between; align-items:flex-end; margin-bottom:16px;">
        <div>
          <h2 class="h2-title anim d1">Flujo de la Unidad y Articulación Final</h2>
          <p class="lead anim d2" style="margin-bottom:0;">Hacé clic en cualquier nodo del diagrama para abrir su explicación detallada.</p>
        </div>
        <button class="btn-primary anim d2" id="animateFlowBtn">▶ Animar recorrido paso a paso</button>
      </div>

      <div class="card anim d3" style="padding:28px 34px;">
        <svg id="flowDiagramSvg" viewBox="0 0 1620 500" width="100%" height="500" role="img" aria-label="Diagrama de flujo instruccional interactivo">
          <!-- Connecting lines -->
          <path id="fl-1" class="flow-line" d="M210 130 L300 130" />
          <path id="fl-2" class="flow-line" d="M620 130 L710 130" />
          <path id="fl-3" class="flow-line" d="M1030 130 L1120 130" />
          <path id="fl-4" class="flow-line" d="M1280 205 L1280 275 L380 275 L380 315" />
          <path id="fl-5" class="flow-line" d="M600 385 L710 385" />
          <path id="fl-6" class="flow-line" d="M1090 385 L1200 385" />

          <!-- Row 1 -->
          <g class="flow-svg-node" data-step="0" data-drill="flow-inicio">
            <rect class="fbox" x="20" y="75" width="190" height="110" rx="18" fill="#eef0f4" stroke="#334155" stroke-width="2.5"/>
            <text x="115" y="122" text-anchor="middle" fill="#334155" font-family="Consolas,monospace" font-size="16" font-weight="700">INICIO</text>
            <text x="115" y="150" text-anchor="middle" fill="#171b23" font-family="Segoe UI,sans-serif" font-size="20" font-weight="700">de Unidad ↗</text>
          </g>

          <g class="flow-svg-node" data-step="1" data-drill="pilar-clase">
            <rect class="fbox" x="300" y="55" width="320" height="150" rx="20" fill="#fdf1ed" stroke="#c84b29" stroke-width="3"/>
            <text x="460" y="102" text-anchor="middle" fill="#c84b29" font-family="Consolas,monospace" font-size="16" font-weight="700">PASO 1 · 20–30 MIN</text>
            <text x="460" y="138" text-anchor="middle" fill="#171b23" font-family="Georgia,serif" font-size="28" font-weight="700">La Clase ↗</text>
            <text x="460" y="170" text-anchor="middle" fill="#4b5563" font-family="Segoe UI,sans-serif" font-size="18">Audiovisual y explicativa</text>
          </g>

          <g class="flow-svg-node" data-step="2" data-drill="pilar-lectura">
            <rect class="fbox" x="710" y="55" width="320" height="150" rx="20" fill="#edf2fc" stroke="#214db0" stroke-width="3"/>
            <text x="870" y="102" text-anchor="middle" fill="#214db0" font-family="Consolas,monospace" font-size="16" font-weight="700">PASO 2 · RITMO PROPIO</text>
            <text x="870" y="138" text-anchor="middle" fill="#171b23" font-family="Georgia,serif" font-size="28" font-weight="700">La Lectura ↗</text>
            <text x="870" y="170" text-anchor="middle" fill="#4b5563" font-family="Segoe UI,sans-serif" font-size="18">Profundización teórica</text>
          </g>

          <g class="flow-svg-node" data-step="3" data-drill="pilar-practica">
            <rect class="fbox" x="1120" y="55" width="320" height="150" rx="20" fill="#ebf6f0" stroke="#177245" stroke-width="3"/>
            <text x="1280" y="102" text-anchor="middle" fill="#177245" font-family="Consolas,monospace" font-size="16" font-weight="700">PASO 3 · FORMATIVA</text>
            <text x="1280" y="138" text-anchor="middle" fill="#171b23" font-family="Georgia,serif" font-size="28" font-weight="700">La Práctica ↗</text>
            <text x="1280" y="170" text-anchor="middle" fill="#4b5563" font-family="Segoe UI,sans-serif" font-size="18">Autoevaluación y entreno</text>
          </g>

          <!-- Row 2 -->
          <g class="flow-svg-node" data-step="4" data-drill="flow-repeticion">
            <rect class="fbox" x="160" y="315" width="440" height="140" rx="20" fill="#eef0f4" stroke="#475569" stroke-width="2.5"/>
            <text x="380" y="366" text-anchor="middle" fill="#475569" font-family="Consolas,monospace" font-size="16" font-weight="700">↻ CICLO MODULAR</text>
            <text x="380" y="404" text-anchor="middle" fill="#171b23" font-family="Segoe UI,sans-serif" font-size="22" font-weight="700">Repetición en cada unidad ↗</text>
          </g>

          <g class="flow-svg-node" data-step="5" data-drill="flow-hito">
            <rect class="fbox" x="710" y="315" width="380" height="140" rx="20" fill="#fdf5e4" stroke="#b86e00" stroke-width="3"/>
            <text x="900" y="364" text-anchor="middle" fill="#b86e00" font-family="Consolas,monospace" font-size="16" font-weight="700">🔒 HITO DE ACCESO (60–70%)</text>
            <text x="900" y="402" text-anchor="middle" fill="#171b23" font-family="Segoe UI,sans-serif" font-size="22" font-weight="700">Restricciones Cruzadas ↗</text>
          </g>

          <g class="flow-svg-node" data-step="6" data-drill="flow-examen">
            <rect class="fbox" x="1200" y="315" width="380" height="140" rx="20" fill="#131720" stroke="#131720" stroke-width="3"/>
            <text x="1390" y="364" text-anchor="middle" fill="#fbbf24" font-family="Consolas,monospace" font-size="16" font-weight="700">🎓 45–50 MIN ESTRICTOS</text>
            <text x="1390" y="402" text-anchor="middle" fill="#fff" font-family="Georgia,serif" font-size="26" font-weight="700">Examen Final ↗</text>
          </g>
        </svg>
        <div id="flowStatusBar" style="margin-top:14px; font-family:var(--font-mono); font-size:18px; color:var(--ink-muted); min-height:28px;">
          Estado: listo para recorrer. Hacé clic en un nodo o en "Animar recorrido paso a paso".
        </div>
      </div>
    </section>

    <!-- SLIDE 5: PILAR 1 - LA CLASE -->
    <section class="slide slide-light">
      <div class="slide-header">
        <span class="kicker">04 · Pilar 1: La Clase</span>
        <span class="slide-num">05 / 12</span>
      </div>
      <h2 class="h2-title anim d1">1. La Clase: Dimensión Audiovisual y Explicativa</h2>
      <p class="lead anim d2">Punto de entrada a la unidad: combina estímulos auditivos y visuales para facilitar la retención en adultos.</p>

      <div class="grid-3 anim d3" style="margin-bottom:26px;">
        <button class="card border-clase drillable" data-drill="clase-video">
          <span class="badge badge-clase">Obligatorio</span>
          <div class="card-title">Video-Lección (.mp4)</div>
          <p><strong>20–30 min máximo.</strong> Apoyo visual, puntero y cámara web.</p>
          <span class="drill-chip">Ver requisitos ↗</span>
        </button>
        <button class="card border-clase drillable" data-drill="clase-audio">
          <span class="badge badge-neutral">Alternativo</span>
          <div class="card-title">Audios Nativos / Podcast</div>
          <p>Grabados desde el botón de micrófono del editor nativo en Recurso Página.</p>
          <span class="drill-chip">Ver cómo cargar ↗</span>
        </button>
        <button class="card border-clase drillable" data-drill="clase-pdf">
          <span class="badge badge-neutral">Opcional</span>
          <div class="card-title">Diapositivas PDF</div>
          <p>Documento sintético descargable para repaso rápido sin volver al video.</p>
          <span class="drill-chip">Ver uso ↗</span>
        </button>
      </div>

      <div class="grid-2 anim d4">
        <!-- Escala temporal comparativa (datos exactos de la fuente) -->
        <div class="card" style="padding:26px 30px;">
          <div class="kicker" style="margin-bottom:10px;">Escala Temporal en el Modelo (min)</div>
          <svg viewBox="0 0 700 185" width="100%" height="185" aria-label="Comparación de rangos de tiempo: video-lección 20-30 min vs examen final 45-50 min">
            <line x1="190" y1="20" x2="190" y2="145" stroke="#cbd5e1" stroke-width="2"/>
            <line x1="286" y1="20" x2="286" y2="145" stroke="#e5e7eb" stroke-width="1" stroke-dasharray="4 4"/>
            <line x1="382" y1="20" x2="382" y2="145" stroke="#e5e7eb" stroke-width="1" stroke-dasharray="4 4"/>
            <line x1="478" y1="20" x2="478" y2="145" stroke="#e5e7eb" stroke-width="1" stroke-dasharray="4 4"/>
            <line x1="574" y1="20" x2="574" y2="145" stroke="#e5e7eb" stroke-width="1" stroke-dasharray="4 4"/>
            <line x1="670" y1="20" x2="670" y2="145" stroke="#cbd5e1" stroke-width="1"/>

            <text x="16" y="64" fill="#171b23" font-size="18" font-weight="700">Video-Lección</text>
            <rect x="190" y="42" width="288" height="32" rx="8" fill="#fdf1ed" stroke="#f0b6a6"/>
            <rect x="382" y="42" width="96" height="32" rx="8" fill="#c84b29"/>
            <text x="488" y="64" fill="#c84b29" font-family="Consolas,monospace" font-size="17" font-weight="700">20–30 min</text>

            <text x="16" y="122" fill="#171b23" font-size="18" font-weight="700">Examen Final</text>
            <rect x="190" y="100" width="480" height="32" rx="8" fill="#fdf5e4" stroke="#e6c88a"/>
            <rect x="622" y="100" width="48" height="32" rx="8" fill="#b86e00"/>
            <text x="190" y="170" text-anchor="middle" fill="#64748b" font-family="Consolas,monospace" font-size="15">0</text>
            <text x="286" y="170" text-anchor="middle" fill="#64748b" font-family="Consolas,monospace" font-size="15">10</text>
            <text x="382" y="170" text-anchor="middle" fill="#64748b" font-family="Consolas,monospace" font-size="15">20</text>
            <text x="478" y="170" text-anchor="middle" fill="#64748b" font-family="Consolas,monospace" font-size="15">30</text>
            <text x="574" y="170" text-anchor="middle" fill="#64748b" font-family="Consolas,monospace" font-size="15">40</text>
            <text x="670" y="170" text-anchor="middle" fill="#64748b" font-family="Consolas,monospace" font-size="15">50 min</text>
            <text x="560" y="122" text-anchor="end" fill="#92400e" font-family="Consolas,monospace" font-size="16" font-weight="700">45–50 min</text>
          </svg>
        </div>

        <!-- Demo interactiva: Abrir en ventana nueva -->
        <div class="card" style="padding:26px 30px;">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
            <span class="kicker">Demo: Apariencia → Mostrar</span>
            <button class="btn-secondary" style="padding:6px 14px; font-size:15px;" data-drill="clase-ajustes">Ajustes + Accesibilidad ↗</button>
          </div>
          <div class="tabs-bar" style="margin-bottom:12px;">
            <button class="tab-btn active" id="winNewBtn" style="padding:7px 16px; font-size:16px;">✓ Ventana nueva</button>
            <button class="tab-btn" id="winSameBtn" style="padding:7px 16px; font-size:16px;">✗ Misma ventana</button>
          </div>
          <div class="demo-browser">
            <div class="demo-browser-bar" id="demoWinBar">
              <span class="win-dot" style="background:#ef4444;"></span>
              <span class="win-dot" style="background:#f59e0b;"></span>
              <span class="win-dot" style="background:#22c55e;"></span>
              <span id="demoWinTabs">Pestaña 1: Aula Moodle · Pestaña 2: Video-Lección</span>
            </div>
            <div class="demo-browser-body" id="demoWinBody">
              Al cerrar el video, <strong>la sesión de Moodle sigue abierta</strong> en la primera pestaña. El estudiante pasa directo a <em>2. La Lectura</em>.
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 6: PILAR 2 - LA LECTURA -->
    <section class="slide slide-light">
      <div class="slide-header">
        <span class="kicker">05 · Pilar 2: La Lectura</span>
        <span class="slide-num">06 / 12</span>
      </div>
      <h2 class="h2-title anim d1">2. La Lectura: Comparador de Formatos en Moodle</h2>
      <p class="lead anim d2">Alterná entre los cuatro recursos admitidos para ver ventajas pedagógicas y cómo se presentan dentro del aula.</p>

      <div class="tabs-bar anim d3" id="lecturaTabs">
        <button class="tab-btn active" data-lec="libro">★ Recurso Libro (Word)</button>
        <button class="tab-btn" data-lec="carpeta">Carpeta de PDFs</button>
        <button class="tab-btn" data-lec="scorm">SCORM / HTML incrustado</button>
        <button class="tab-btn" data-lec="enlaces">Enlaces Web</button>
      </div>

      <div id="lecturaPanel" class="grid-2 anim d4"></div>
    </section>

    <!-- SLIDE 7: PILAR 3 - LA PRÁCTICA (INTERACTIVO) -->
    <section class="slide slide-light">
      <div class="slide-header">
        <span class="kicker">06 · Pilar 3: La Práctica</span>
        <span class="slide-num">07 / 12</span>
      </div>
      <div style="display:flex; justify-content:space-between; align-items:flex-end; margin-bottom:14px;">
        <div>
          <h2 class="h2-title anim d1">3. La Práctica: Trivia Gamificada (SCORM)</h2>
          <p class="lead anim d2" style="margin-bottom:0;">Entrenamiento formativo para reducir el estrés antes del examen final. Probá las dos modalidades en vivo.</p>
        </div>
        <button class="btn-secondary anim d2" data-drill="pilar-practica">Ver ficha completa ↗</button>
      </div>

      <div class="tabs-bar anim d3" id="practicaTabs">
        <button class="tab-btn active" data-prac="match">Modalidad 2: Conectar Bloques (Jugable)</button>
        <button class="tab-btn" data-prac="mc">Modalidad 1: Multiple Choice / V-F (Jugable)</button>
      </div>

      <div id="practicaPanel" class="card anim d4" style="padding:26px 32px; min-height:430px;"></div>
    </section>

    <!-- SLIDE 8: AJUSTES MOODLE LA PRÁCTICA + SIMULADOR ANTI-TRAMPA -->
    <section class="slide slide-light">
      <div class="slide-header">
        <span class="kicker">07 · Parametrización en Moodle</span>
        <span class="slide-num">08 / 12</span>
      </div>
      <h2 class="h2-title anim d1">Ajustes Técnicos para Cuestionarios Formativos</h2>
      <p class="lead anim d2">Hacé clic en cada ajuste para ver su explicación y probá el simulador de aleatorización en vivo.</p>

      <div class="grid-4 anim d3" style="margin-bottom:24px;">
        <button class="card drillable" style="padding:22px;" data-drill="prac-depuracion">
          <span class="badge badge-practica">Ajuste 1</span>
          <div class="card-title" style="font-size:23px;">Sin "P1" rígido</div>
          <p style="font-size:17px;">Eliminar numeración fija en enunciados.</p>
          <span class="drill-chip">Detalle ↗</span>
        </button>
        <button class="card drillable" style="padding:22px;" data-drill="prac-azar">
          <span class="badge badge-practica">Ajuste 2</span>
          <div class="card-title" style="font-size:23px;">Ordenar al azar</div>
          <p style="font-size:17px;">Desordenar preguntas y opciones.</p>
          <span class="drill-chip">Detalle ↗</span>
        </button>
        <button class="card drillable" style="padding:22px;" data-drill="prac-calificacion">
          <span class="badge badge-practica">Ajuste 3</span>
          <div class="card-title" style="font-size:23px;">6–7/10 · Más alta</div>
          <p style="font-size:17px;">2–3 intentos o sin límite.</p>
          <span class="drill-chip">Detalle ↗</span>
        </button>
        <button class="card drillable" style="padding:22px;" data-drill="prac-feedback">
          <span class="badge badge-practica">Ajuste 4</span>
          <div class="card-title" style="font-size:23px;">Feedback inmediato</div>
          <p style="font-size:17px;">Aprendizaje guiado en cada respuesta.</p>
          <span class="drill-chip">Detalle ↗</span>
        </button>
      </div>

      <!-- Simulador Anti-Trampa -->
      <div class="card anim d4" style="padding:22px 28px;">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:14px;">
          <div style="display:flex; align-items:center; gap:18px;">
            <span class="badge badge-neutral" style="margin:0;">Simulador interactivo</span>
            <label style="font-size:18px; font-weight:600; cursor:pointer; display:flex; align-items:center; gap:8px;">
              <input type="checkbox" id="toggleStripP1" checked style="width:20px;height:20px;accent-color:var(--c-practica);">
              Depurar prefijos ("P1", "P2")
            </label>
          </div>
          <button class="btn-primary" id="shuffleSimBtn" style="padding:10px 22px; font-size:17px;">↻ Generar nuevo intento al azar</button>
        </div>
        <div class="sim-q-list" id="simQuestionsList"></div>
      </div>
    </section>

    <!-- SLIDE 9: CONFIGURACIÓN GENERAL DEL AULA -->
    <section class="slide slide-light">
      <div class="slide-header">
        <span class="kicker">08 · Entorno y Navegación</span>
        <span class="slide-num">09 / 12</span>
      </div>
      <h2 class="h2-title anim d1">Configuración General del Aula en Moodle</h2>
      <p class="lead anim d2">Compará los dos formatos de curso admitidos. La estructura visual debe definirse antes de subir materiales.</p>

      <div class="grid-2 anim d3">
        <div>
          <div class="tabs-bar" id="formatTabs">
            <button class="tab-btn active" data-fmt="secciones">Secciones personalizadas</button>
            <button class="tab-btn" data-fmt="botones">Formato de botones</button>
          </div>
          <div class="moodle-mock" id="moodleFormatMock"></div>
        </div>
        <div style="display:flex; flex-direction:column; gap:24px;">
          <button class="card border-clase drillable" style="background:var(--c-clase-bg);" data-drill="aula-regla">
            <span class="badge badge-clase">⚠ Regla Crítica</span>
            <div class="card-title">Definir al crear el aula</div>
            <p style="color:var(--ink);">El formato del curso debe elegirse <strong>antes de agregar contenidos</strong> para evitar pérdida de información o quiebres estructurales.</p>
            <span class="drill-chip" style="color:var(--c-clase);">Ver consecuencia y recomendación ↗</span>
          </button>
          <div class="card">
            <span class="badge badge-neutral">Ventaja compartida</span>
            <div class="card-title">Cero "raptos de originalidad"</div>
            <p>Ambos formatos sostienen un entorno ordenado, previsible y compatible con la secuencia obligatoria <strong>1. La Clase → 2. La Lectura → 3. La Práctica</strong> en todas las unidades.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 10: EXAMEN FINAL Y SIMULADOR DE CANDADO -->
    <section class="slide slide-light">
      <div class="slide-header">
        <span class="kicker">09 · Articulación con el Examen Final</span>
        <span class="slide-num">10 / 12</span>
      </div>
      <h2 class="h2-title anim d1">Simulador de Restricción de Acceso y Certificación</h2>
      <p class="lead anim d2">Ajustá los puntajes formativos de cada unidad y probá cómo el candado visual del Examen Final responde al umbral configurado.</p>

      <div class="two-col-wide anim d3">
        <div class="card" style="padding:28px 34px;">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:22px; flex-wrap:wrap; gap:12px;">
            <span class="badge badge-neutral" style="margin:0;">Simulador interactivo · valores ajustables</span>
            <div class="tabs-bar" style="margin:0;">
              <button class="tab-btn active" id="thr60Btn" style="padding:7px 16px; font-size:16px;">Umbral 60%</button>
              <button class="tab-btn" id="thr70Btn" style="padding:7px 16px; font-size:16px;">Umbral 70%</button>
            </div>
          </div>
          <div id="unitSlidersContainer"></div>
          <div style="display:flex; gap:12px; margin-top:20px;">
            <button class="btn-secondary" style="font-size:16px; padding:9px 18px;" id="presetFailBtn">Simular 1 unidad pendiente</button>
            <button class="btn-secondary" style="font-size:16px; padding:9px 18px;" id="presetPassBtn">Simular todo aprobado</button>
          </div>
        </div>

        <div id="lockStatusCard" class="card border-examen" style="padding:30px 32px; text-align:center;">
          <svg id="lockIconSvg" viewBox="0 0 120 120" width="120" height="120" style="margin:0 auto 10px auto; display:block;" aria-label="Estado del candado del Examen Final"></svg>
          <div id="lockBadge" class="badge badge-examen" style="font-size:17px;">EXAMEN BLOQUEADO</div>
          <div id="lockHeadline" class="card-title" style="font-size:30px; margin-top:12px;">Faltan unidades por aprobar</div>
          <p id="lockDetail" style="font-size:19px; margin-bottom:20px;">El candado visual permanece activo hasta alcanzar el mínimo en cada práctica previa.</p>
          <div style="text-align:left; border-top:2px solid var(--border); padding-top:18px; font-size:18px; line-height:1.5; color:var(--ink-muted);">
            <div><strong>Banco:</strong> preguntas aleatorizadas</div>
            <div><strong>Límite temporal:</strong> 45–50 min estrictos</div>
            <div><strong>Calificación:</strong> definitiva o "más alta"</div>
            <div><strong>Consigna:</strong> duración, intentos y mínimo</div>
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 11: CHECKLIST OPERATIVO EN MOODLE -->
    <section class="slide slide-light">
      <div class="slide-header">
        <span class="kicker">10 · Auditoría de Implementación</span>
        <span class="slide-num">11 / 12</span>
      </div>
      <div style="display:flex; justify-content:space-between; align-items:flex-end; gap:20px; margin-bottom:14px;">
        <div>
          <h2 class="h2-title anim d1">Checklist de Control en Moodle</h2>
          <p class="lead anim d2" style="margin-bottom:0;">Filtrá por pilar y verificá cada ajuste antes de habilitar el curso (se guarda en tu navegador).</p>
        </div>
        <div class="anim d2" style="text-align:right; min-width:260px;">
          <div style="font-family:var(--font-mono); font-size:20px; font-weight:700; color:var(--c-practica);" id="checkProgressTxt">0 / 14 verificados</div>
          <div style="height:12px; background:#e5e2d9; border-radius:999px; overflow:hidden; margin-top:6px;">
            <div id="checkProgressBar" style="height:100%; width:0%; background:var(--c-practica); transition:width 0.3s ease;"></div>
          </div>
        </div>
      </div>

      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px;" class="anim d3">
        <div class="tabs-bar" id="checkFilters" style="margin-bottom:6px;">
          <button class="tab-btn active" data-grp="Todos">Todos</button>
          <button class="tab-btn" data-grp="General">General</button>
          <button class="tab-btn" data-grp="La Clase">La Clase</button>
          <button class="tab-btn" data-grp="La Lectura">La Lectura</button>
          <button class="tab-btn" data-grp="La Práctica">La Práctica</button>
          <button class="tab-btn" data-grp="Examen Final">Examen Final</button>
        </div>
        <button class="btn-secondary" style="font-size:15px; padding:8px 16px;" id="clearCheckBtn">Reiniciar marcas</button>
      </div>

      <div class="check-grid anim d4" id="checklistGrid"></div>
    </section>

    <!-- SLIDE 12: CIERRE (DIFERENCIADO SEGÚN VERSIÓN) -->
    <section class="slide slide-dark">
      ${slide12Content}
    </section>

    <!-- MODAL DE DRILLDOWN (INTERNO AL STAGE 1920x1080) -->
    <div class="drill-backdrop" id="drillBackdrop" role="dialog" aria-modal="true" aria-labelledby="drillTitle">
      <div class="drill-modal">
        <div class="drill-head">
          <div>
            <div class="drill-breadcrumb" id="drillBreadcrumb"></div>
            <span class="badge" id="drillTag"></span>
            <h3 id="drillTitle" style="font-size:42px; margin-top:10px;"></h3>
          </div>
          <button class="drill-close" id="drillCloseBtn" aria-label="Cerrar detalle (Esc)">×</button>
        </div>
        <p id="drillLead" style="font-size:24px; line-height:1.45; color:var(--ink-muted); margin:0;"></p>
        <div id="drillSections"></div>
      </div>
    </div>

  </div>
</div>

<!-- External Controls (Outside 1920x1080 stage) -->
<div class="deck-controls" id="deckControls">
  <button id="prevBtn" title="Anterior (←)">← Ant</button>
  <span id="slideCounter" class="ctrl-mono" style="min-width:58px; text-align:center;">1 / 12</span>
  <button id="nextBtn" title="Siguiente (→)">Sig →</button>
  <span class="ctrl-sep"></span>
  <button id="indexBtn" title="Índice de diapositivas (M)">Índice [M]</button>
  ${videoControlsHtml}
</div>

<button class="chrome-restore-btn" id="restoreChromeBtn" title="Mostrar controles (H)">Mostrar barra [H]</button>

<!-- Índice visual rápido -->
<div class="index-overlay" id="indexOverlay">
  <div class="index-panel">
    <div style="display:flex; justify-content:space-between; align-items:center;">
      <h3 style="margin:0; font-family:var(--font-display); font-size:26px;">Índice de la Presentación</h3>
      <button class="btn-outline-light" id="closeIndexBtn" style="padding:6px 14px; font-size:14px;">Cerrar [Esc]</button>
    </div>
    <div class="index-grid" id="indexGrid"></div>
  </div>
</div>

${videoDrawerHtml}

<script>
(function () {
  const MODE = '${mode}';
  const DRILLDOWNS = ${JSON.stringify(DRILLDOWNS)};
  const SLIDE_TITLES = ${JSON.stringify(SLIDE_TITLES)};
  const CHECKLIST_ITEMS = ${JSON.stringify(CHECKLIST_ITEMS)};
  const AULA_QUIZ_ITEMS = ${JSON.stringify(AULA_QUIZ_ITEMS)};
  ${scriptDataBlock}

  const stage = document.getElementById('deckStage');
  const slides = Array.from(document.querySelectorAll('.slide'));
  const progressFill = document.getElementById('stageProgressFill');
  const counter = document.getElementById('slideCounter');
  const prevBtn = document.getElementById('prevBtn');
  const nextBtn = document.getElementById('nextBtn');
  const indexBtn = document.getElementById('indexBtn');
  const indexOverlay = document.getElementById('indexOverlay');
  const indexGrid = document.getElementById('indexGrid');
  const closeIndexBtn = document.getElementById('closeIndexBtn');
  const deckControls = document.getElementById('deckControls');
  const restoreChromeBtn = document.getElementById('restoreChromeBtn');

  let current = 0;

  // --- Stage Fit (1920x1080 invariant) ---
  function fitStage() {
    const scale = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
    const tx = (window.innerWidth - 1920 * scale) / 2;
    const ty = (window.innerHeight - 1080 * scale) / 2;
    stage.style.transform = 'translate(' + tx + 'px,' + ty + 'px) scale(' + scale + ')';
  }
  window.addEventListener('resize', fitStage);
  fitStage();

  // --- Navigation ---
  function formatTime(sec) {
    const m = Math.floor(sec / 60);
    const s = sec % 60;
    return m + ':' + String(s).padStart(2, '0');
  }

  function showSlide(idx) {
    current = Math.max(0, Math.min(slides.length - 1, idx));
    slides.forEach((s, i) => {
      s.classList.toggle('active', i === current);
      s.classList.toggle('visible', i === current);
    });
    counter.textContent = (current + 1) + ' / ' + slides.length;
    progressFill.style.width = ((current + 1) / slides.length * 100).toFixed(2) + '%';
    if (MODE === 'video') {
      const sc = VIDEO_SCRIPTS[current];
      document.getElementById('scriptTitle').textContent = 'Guión · Slide ' + (current + 1) + ' de ' + slides.length;
      document.getElementById('scriptText').textContent = sc.text;
      document.getElementById('scriptDur').textContent = '~' + sc.durationSec + 's';
      document.getElementById('recTimer').textContent = '~' + formatTime(sc.durationSec);
    }
    Array.from(indexGrid.children).forEach((el, i) => el.classList.toggle('current', i === current));
    closeDrill();
  }

  prevBtn.addEventListener('click', () => showSlide(current - 1));
  nextBtn.addEventListener('click', () => showSlide(current + 1));
  document.getElementById('startBtn').addEventListener('click', () => showSlide(1));

  // Orbit jump buttons on slide 1
  document.querySelectorAll('[data-jump]').forEach(el => {
    el.addEventListener('click', () => showSlide(Number(el.dataset.jump)));
  });

  // --- Slide Index Overlay ---
  SLIDE_TITLES.forEach((title, i) => {
    const b = document.createElement('button');
    b.className = 'index-card';
    b.innerHTML = '<div style="font-family:var(--font-mono);font-size:12px;color:#94a3b8;">SLIDE ' + String(i + 1).padStart(2, '0') + '</div><div style="font-size:15px;font-weight:600;margin-top:4px;">' + title + '</div>';
    b.addEventListener('click', () => { showSlide(i); indexOverlay.classList.remove('open'); });
    indexGrid.appendChild(b);
  });
  function toggleIndex() { indexOverlay.classList.toggle('open'); }
  indexBtn.addEventListener('click', toggleIndex);
  document.getElementById('openIndexHeroBtn').addEventListener('click', toggleIndex);
  closeIndexBtn.addEventListener('click', () => indexOverlay.classList.remove('open'));

  // --- Video Script Drawer & Clean Recording Mode ---
  if (MODE === 'video') {
    const scriptBtn = document.getElementById('scriptBtn');
    const scriptDrawer = document.getElementById('scriptDrawer');
    const hideChromeBtn = document.getElementById('hideChromeBtn');
    window._toggleScript = () => {
      const open = scriptDrawer.classList.toggle('open');
      scriptBtn.classList.toggle('active-btn', open);
    };
    window._toggleChrome = () => {
      const hid = deckControls.classList.toggle('hidden-chrome');
      restoreChromeBtn.classList.toggle('show', hid);
      if (hid) scriptDrawer.classList.remove('open');
    };
    scriptBtn.addEventListener('click', window._toggleScript);
    hideChromeBtn.addEventListener('click', window._toggleChrome);
    restoreChromeBtn.addEventListener('click', window._toggleChrome);
  }

  // --- Drilldown Modal & Exploration Progress ---
  const drillBackdrop = document.getElementById('drillBackdrop');
  const drillCloseBtn = document.getElementById('drillCloseBtn');
  const EXPLORE_KEY = 'tripartita_explored_' + MODE;
  const CORE_DRILLS = ['pilar-clase','pilar-lectura','pilar-practica','fund-carga','fund-predictibilidad','fund-abandono','clase-video','clase-ajustes','prac-depuracion','prac-azar','prac-calificacion','aula-regla'];
  let explored = new Set();
  try {
    const saved = JSON.parse(localStorage.getItem(EXPLORE_KEY) || '[]');
    if (Array.isArray(saved)) explored = new Set(saved);
  } catch (e) {}

  function updateExploreUI() {
    document.querySelectorAll('[data-drill]').forEach(el => {
      if (explored.has(el.dataset.drill)) el.classList.add('explored');
    });
    if (MODE === 'aula') {
      const count = CORE_DRILLS.filter(id => explored.has(id)).length;
      const pct = Math.round((count / CORE_DRILLS.length) * 100);
      const badge = document.getElementById('exploreBadge');
      if (badge) badge.textContent = count + ' / ' + CORE_DRILLS.length + ' fichas';
      const fp = document.getElementById('finalExplorePct');
      const fb = document.getElementById('finalExploreBar');
      const ft = document.getElementById('finalExploreTxt');
      if (fp) fp.textContent = pct + '%';
      if (fb) fb.style.width = pct + '%';
      if (ft) ft.textContent = count === CORE_DRILLS.length
        ? '¡Recorrido completo! Exploraste todas las fichas principales.'
        : 'Exploraste ' + count + ' de ' + CORE_DRILLS.length + ' fichas clave. Podés volver con [M] en cualquier momento.';
    }
  }

  function openDrill(key) {
    const d = DRILLDOWNS[key];
    if (!d) return;
    document.getElementById('drillBreadcrumb').textContent = d.breadcrumb;
    const tag = document.getElementById('drillTag');
    tag.textContent = d.tag;
    tag.className = 'badge badge-' + d.accent;
    document.getElementById('drillTitle').textContent = d.title;
    document.getElementById('drillLead').textContent = d.lead;
    document.getElementById('drillSections').innerHTML = d.sections.map(s =>
      '<div class="drill-section"><h4>' + s.heading + '</h4><ul>' +
      s.bullets.map(b => '<li>' + b + '</li>').join('') + '</ul></div>'
    ).join('');
    drillBackdrop.classList.add('open');
    explored.add(key);
    try { localStorage.setItem(EXPLORE_KEY, JSON.stringify(Array.from(explored))); } catch (e) {}
    updateExploreUI();
  }

  function closeDrill() { drillBackdrop.classList.remove('open'); }
  drillCloseBtn.addEventListener('click', closeDrill);
  drillBackdrop.addEventListener('click', (e) => { if (e.target === drillBackdrop) closeDrill(); });
  document.querySelectorAll('[data-drill]').forEach(el => {
    el.addEventListener('click', () => openDrill(el.dataset.drill));
  });

  // --- Keyboard shortcuts ---
  document.addEventListener('keydown', (e) => {
    if (e.target && (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA')) return;
    if (e.key === 'Escape') {
      closeDrill();
      indexOverlay.classList.remove('open');
      return;
    }
    if (drillBackdrop.classList.contains('open') || indexOverlay.classList.contains('open')) return;
    if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {
      e.preventDefault(); showSlide(current + 1);
    } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
      e.preventDefault(); showSlide(current - 1);
    } else if (e.key.toLowerCase() === 'm') {
      toggleIndex();
    } else if (MODE === 'video' && e.key.toLowerCase() === 'g') {
      window._toggleScript();
    } else if (MODE === 'video' && e.key.toLowerCase() === 'h') {
      window._toggleChrome();
    }
  });

  // --- SLIDE 3: Load Distribution SVG Chart (Illustrative) ---
  const loadSvg = document.getElementById('loadChartSvg');
  const loadCaption = document.getElementById('loadChartCaption');
  function renderLoadChart(modeType) {
    const units = modeType === 'tripartita'
      ? [
          { label: 'Unidad 1', v: 25, color: '#177245', note: 'Hito 1' },
          { label: 'Unidad 2', v: 25, color: '#177245', note: 'Hito 2' },
          { label: 'Unidad 3', v: 25, color: '#177245', note: 'Hito 3' },
          { label: 'Examen Final', v: 25, color: '#b86e00', note: 'Cierre' }
        ]
      : [
          { label: 'Unidad 1', v: 8, color: '#cbd5e1', note: 'Sin hito' },
          { label: 'Unidad 2', v: 8, color: '#cbd5e1', note: 'Sin hito' },
          { label: 'Unidad 3', v: 10, color: '#cbd5e1', note: 'Sin hito' },
          { label: 'Acumulado Final', v: 74, color: '#c84b29', note: 'Sobrecarga' }
        ];
    let svgHtml = '<line x1="90" y1="176" x2="1500" y2="176" stroke="#cbd5e1" stroke-width="2"/>';
    units.forEach((u, i) => {
      const x = 180 + i * 330;
      const h = Math.round((u.v / 80) * 140);
      const y = 176 - h;
      svgHtml += '<rect x="' + x + '" y="' + y + '" width="190" height="' + h + '" rx="12" fill="' + u.color + '" opacity="0.92"/>';
      svgHtml += '<text x="' + (x + 95) + '" y="' + (y - 10) + '" text-anchor="middle" fill="' + (u.color === '#cbd5e1' ? '#64748b' : u.color) + '" font-family="Consolas,monospace" font-size="18" font-weight="700">' + u.note + '</text>';
      svgHtml += '<text x="' + (x + 95) + '" y="206" text-anchor="middle" fill="#171b23" font-family="Segoe UI,sans-serif" font-size="19" font-weight="600">' + u.label + '</text>';
    });
    loadSvg.innerHTML = svgHtml;
    loadCaption.textContent = modeType === 'tripartita'
      ? 'Esquema ilustrativo: dividir en pequeños hitos de autoevaluación parcial mantiene la continuidad y evita la acumulación masiva.'
      : 'Esquema ilustrativo: sin autoevaluaciones parciales, la carga y la incertidumbre se concentran al final, aumentando el riesgo de deserción (~70% en cursos autoadministrados).';
  }
  document.getElementById('modeTripartitaBtn').addEventListener('click', (e) => {
    e.target.classList.add('active');
    document.getElementById('modeAcumuladaBtn').classList.remove('active');
    renderLoadChart('tripartita');
  });
  document.getElementById('modeAcumuladaBtn').addEventListener('click', (e) => {
    e.target.classList.add('active');
    document.getElementById('modeTripartitaBtn').classList.remove('active');
    renderLoadChart('acumulada');
  });
  renderLoadChart('tripartita');

  // --- SLIDE 4: Step-by-step flow animation ---
  const flowLabels = [
    'Inicio de Unidad: formato definido previamente y encabezado accesible.',
    '1. La Clase: video-lección (.mp4) de 20–30 min o audio nativo.',
    '2. La Lectura: bibliografía mediada en Recurso Libro, Carpeta, SCORM o enlaces.',
    '3. La Práctica: trivia gamificada SCORM con feedback inmediato.',
    'Repetición idéntica en cada unidad temática del curso.',
    'Hito de Acceso: candado visual hasta aprobar 60%–70% en cada práctica previa.',
    'Examen Final Sumativo: banco aleatorizado, 45–50 min estrictos y consigna clara.'
  ];
  let flowTimer = null;
  document.getElementById('animateFlowBtn').addEventListener('click', () => {
    if (flowTimer) clearInterval(flowTimer);
    let step = 0;
    const nodes = document.querySelectorAll('.flow-svg-node');
    const lines = [1,2,3,4,5,6].map(n => document.getElementById('fl-' + n));
    const status = document.getElementById('flowStatusBar');
    function applyStep(s) {
      nodes.forEach(n => n.classList.toggle('step-highlight', Number(n.dataset.step) === s));
      lines.forEach((l, i) => l.classList.toggle('flow-line-active', i < s));
      status.textContent = 'Paso ' + (s + 1) + ' / 7 — ' + flowLabels[s];
    }
    applyStep(0);
    flowTimer = setInterval(() => {
      step++;
      if (step >= 7) { clearInterval(flowTimer); flowTimer = null; return; }
      applyStep(step);
    }, 1150);
  });

  // --- SLIDE 5: Window Demo ---
  document.getElementById('winNewBtn').addEventListener('click', (e) => {
    e.target.classList.add('active');
    document.getElementById('winSameBtn').classList.remove('active');
    document.getElementById('demoWinTabs').textContent = 'Pestaña 1: Aula Moodle · Pestaña 2: Video-Lección';
    document.getElementById('demoWinBody').innerHTML = 'Al cerrar el video, <strong>la sesión de Moodle sigue abierta</strong> en la primera pestaña. El estudiante pasa directo a <em>2. La Lectura</em>.';
  });
  document.getElementById('winSameBtn').addEventListener('click', (e) => {
    e.target.classList.add('active');
    document.getElementById('winNewBtn').classList.remove('active');
    document.getElementById('demoWinTabs').textContent = 'Pestaña única: Reproductor externo (Moodle reemplazado)';
    document.getElementById('demoWinBody').innerHTML = '<span style="color:var(--c-clase);font-weight:700;">⚠ Riesgo real:</span> al finalizar y cerrar la ventana, el cursante <strong>abandona su sesión de Moodle por error</strong> y pierde el hilo de la unidad.';
  });

  // --- SLIDE 6: Lectura Comparator ---
  const LECTURA_DATA = {
    libro: {
      badge: 'badge-lectura', tag: 'Recurso Promovido',
      title: 'Recurso Libro (importación desde Word)',
      desc: 'Permite importar capítulos directamente desde archivos .docx, manteniendo fidelidad visual imposible de replicar con el editor HTML nativo de Moodle.',
      bullets: ['Conserva colores de texto (como rojo o celeste).', 'Mantiene tablas estructuradas y estilos gráficos complejos.', 'Estructura modular por capítulos navegables a ritmo propio.'],
      preview: '<div class="doc-preview"><div style="font-weight:700;color:#214db0;margin-bottom:6px;">Capítulo 2 · Marco Conceptual (importado de Word)</div><p style="font-size:17px;margin:0;">Los términos en <span style="color:#c84b29;font-weight:700;">rojo</span> indican requisitos obligatorios y los destacados en <span style="color:#0284c7;font-weight:700;">celeste</span> marcan definiciones clave.</p><table class="mini-table"><tr><th>Concepto</th><th>Editor Nativo</th><th>Libro desde Word</th></tr><tr><td>Tablas y colores</td><td>Limitado</td><td><strong>Conservado 100%</strong></td></tr></table></div>'
    },
    carpeta: {
      badge: 'badge-neutral', tag: 'Orden Visual',
      title: 'Recurso Carpeta (PDFs descargables)',
      desc: 'Cuando se entregan múltiples lecturas complementarias en PDF, agruparlas en una Carpeta evita sobrecargar la página principal del curso.',
      bullets: ['Mantiene limpia la vista vertical o de botones de la unidad.', 'Ideal para materiales imprimibles y anexos normativos.', 'Descarga individual o completa en un solo clic.'],
      preview: '<div class="doc-preview"><div style="font-weight:700;margin-bottom:10px;">📁 Lecturas Complementarias — Unidad 1</div><div style="padding:8px 12px;background:#f4f2ec;border-radius:8px;margin-bottom:8px;">📄 Anexo A — Guía de estudio.pdf</div><div style="padding:8px 12px;background:#f4f2ec;border-radius:8px;margin-bottom:8px;">📄 Anexo B — Normativa vigente.pdf</div><div style="padding:8px 12px;background:#f4f2ec;border-radius:8px;">📄 Anexo C — Casos prácticos.pdf</div></div>'
    },
    scorm: {
      badge: 'badge-practica', tag: 'Embebido en el Aula',
      title: 'SCORM / HTML incrustado',
      desc: 'Textos creados como objetos SCORM o archivos HTML adjuntos e incrustados para visualización directa dentro del aula virtual.',
      bullets: ['Experiencia integrada sin abandonar la ventana del curso.', 'Útil para bibliografía mediada con jerarquía visual propia.', 'Compatible con navegación interactiva interna.'],
      preview: '<div class="doc-preview" style="border-left:6px solid #177245;"><div style="font-family:var(--font-mono);font-size:14px;color:#177245;margin-bottom:6px;">VISOR EMBEBIDO EN MOODLE</div><div style="font-weight:700;margin-bottom:6px;">Documento HTML / SCORM de Lectura</div><p style="font-size:17px;margin:0;color:#4b5563;">El estudiante lee, desplaza y navega las secciones sin abrir descargas externas.</p></div>'
    },
    enlaces: {
      badge: 'badge-examen', tag: 'Acceso Online',
      title: 'Enlaces web a documentos externos',
      desc: 'Hipervínculos hacia páginas web con documentos públicos o repositorios para lectura directa en línea.',
      bullets: ['Mantiene actualizados documentos que cambian externamente.', 'Complementa el núcleo obligatorio del Recurso Libro.', 'Se recomienda abrirlos en ventana nueva para proteger la sesión.'],
      preview: '<div class="doc-preview"><div style="font-family:var(--font-mono);font-size:14px;color:#b86e00;margin-bottom:8px;">RECURSO URL EXTERNO</div><p style="font-size:18px;margin:0;">🔗 <strong style="color:#214db0;text-decoration:underline;">Portal de documentación oficial</strong></p><p style="font-size:16px;margin:8px 0 0 0;color:#4b5563;">Configurado con Apariencia → Mostrar → "Abrir en ventana nueva".</p></div>'
    }
  };
  function renderLectura(key) {
    const d = LECTURA_DATA[key];
    document.getElementById('lecturaPanel').innerHTML =
      '<div class="card border-lectura"><span class="badge ' + d.badge + '">' + d.tag + '</span><div class="card-title">' + d.title + '</div><p>' + d.desc + '</p><ul>' + d.bullets.map(b => '<li>' + b + '</li>').join('') + '</ul></div>' +
      '<div class="card" style="background:var(--surface-alt);">' + '<div class="kicker" style="margin-bottom:14px;">Vista previa en el aula</div>' + d.preview + '</div>';
  }
  document.querySelectorAll('#lecturaTabs .tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('#lecturaTabs .tab-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      renderLectura(btn.dataset.lec);
    });
  });
  renderLectura('libro');

  // --- SLIDE 7: Practica Playable Modes ---
  const MATCH_PAIRS = [
    { id: 'c', term: '1. La Clase', def: 'Video-lección (.mp4) o audio nativo de 20–30 min máx.' },
    { id: 'l', term: '2. La Lectura', def: 'Recurso Libro importado de Word, Carpeta PDF o SCORM.' },
    { id: 'p', term: '3. La Práctica', def: 'Trivia formativa que entrena en Moodle y baja la ansiedad.' },
    { id: 'r', term: 'Restricción de Acceso', def: 'Candado visual hasta aprobar 60%–70% en cada unidad.' }
  ];
  function renderPractica(tab) {
    const box = document.getElementById('practicaPanel');
    if (tab === 'match') {
      const defs = [...MATCH_PAIRS].sort(() => Math.random() - 0.5);
      let selTerm = null;
      let done = new Set();
      box.innerHTML =
        '<div style="display:flex;justify-content:space-between;align-items:center;"><div style="font-size:21px;font-weight:700;">Conectar Bloques: elegí un concepto y luego su significado</div><div id="matchScore" class="mono-tag">0 / 4 conectados</div></div>' +
        '<div class="match-grid"><div class="match-col" id="mTerms">' +
        MATCH_PAIRS.map(p => '<button class="match-btn" data-term="' + p.id + '">' + p.term + '</button>').join('') +
        '</div><div class="match-col" id="mDefs">' +
        defs.map(p => '<button class="match-btn" data-def="' + p.id + '">' + p.def + '</button>').join('') +
        '</div></div><div id="matchMsg" style="margin-top:16px;font-size:19px;color:var(--ink-muted);">Hacé clic en un concepto de la izquierda para empezar.</div>';
      box.querySelectorAll('[data-term]').forEach(btn => {
        btn.addEventListener('click', () => {
          if (done.has(btn.dataset.term)) return;
          box.querySelectorAll('[data-term]').forEach(b => b.classList.remove('selected'));
          btn.classList.add('selected');
          selTerm = btn.dataset.term;
        });
      });
      box.querySelectorAll('[data-def]').forEach(btn => {
        btn.addEventListener('click', () => {
          if (!selTerm || done.has(btn.dataset.def)) return;
          if (selTerm === btn.dataset.def) {
            done.add(selTerm);
            box.querySelector('[data-term="' + selTerm + '"]').classList.remove('selected');
            box.querySelector('[data-term="' + selTerm + '"]').classList.add('matched');
            btn.classList.add('matched');
            document.getElementById('matchScore').textContent = done.size + ' / 4 conectados';
            document.getElementById('matchMsg').textContent = done.size === 4
              ? '✓ ¡Excelente! Todos los conceptos quedaron asociados correctamente.'
              : '✓ Asociación correcta. Elegí otro concepto.';
            selTerm = null;
          } else {
            btn.classList.add('wrong');
            document.getElementById('matchMsg').textContent = '✗ No coincide. Revisá la función de ese pilar e intentá de nuevo.';
            setTimeout(() => btn.classList.remove('wrong'), 450);
          }
        });
      });
    } else {
      box.innerHTML =
        '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;"><div style="font-size:21px;font-weight:700;">Ejemplo de reactivo Multiple Choice (4 opciones · Trivia SCORM)</div><span class="badge badge-practica" style="margin:0;">Consigna: sin límite · feedback inmediato</span></div>' +
        '<p style="font-size:23px;font-weight:600;color:var(--ink);margin:0 0 18px 0;">¿Cuál es el propósito principal de las actividades de "3. La Práctica" además de verificar la comprensión?</p>' +
        '<div class="grid-2" id="mcDemoOpts">' +
          '<button class="match-btn" data-ok="0">Reemplazar completamente las lecturas obligatorias</button>' +
          '<button class="match-btn" data-ok="1">Entrenar al alumno en la interfaz de Moodle para reducir el estrés</button>' +
          '<button class="match-btn" data-ok="0">Reemplazar el Examen Final Sumativo</button>' +
          '<button class="match-btn" data-ok="0">Impedir que el estudiante vea el video de la unidad</button>' +
        '</div>' +
        '<div id="mcDemoFb" style="margin-top:20px;font-size:20px;color:var(--ink-muted);">Seleccioná una opción para recibir retroalimentación pedagógica inmediata.</div>';
      box.querySelectorAll('#mcDemoOpts .match-btn').forEach(btn => {
        btn.addEventListener('click', () => {
          const ok = btn.dataset.ok === '1';
          box.querySelectorAll('#mcDemoOpts .match-btn').forEach(b => { b.classList.remove('matched', 'wrong'); });
          btn.classList.add(ok ? 'matched' : 'wrong');
          document.getElementById('mcDemoFb').innerHTML = ok
            ? '<strong style="color:var(--c-practica);">✓ Correcto:</strong> La Práctica funciona como entrenamiento amigable para llegar con menos ansiedad al examen final.'
            : '<strong style="color:var(--c-clase);">✗ Incorrecto:</strong> no reemplaza la clase, la lectura ni el examen; su función extra es entrenar en la interfaz de Moodle.';
        });
      });
    }
  }
  document.querySelectorAll('#practicaTabs .tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('#practicaTabs .tab-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      renderPractica(btn.dataset.prac);
    });
  });
  renderPractica('match');

  // --- SLIDE 8: Anti-trampa Simulator ---
  const SIM_QS = [
    { prefix: 'P1. ', q: '¿Qué opción de Apariencia evita cierres accidentales de sesión?', opts: ['Abrir en ventana nueva', 'Incrustar sin marco', 'Forzar descarga', 'Ocultar enlace'], ans: 'Abrir en ventana nueva', fb: 'Evita que el alumno cierre Moodle al cerrar la pestaña del video.' },
    { prefix: 'P2. ', q: '¿Qué recurso conserva colores y tablas al importar desde Word?', opts: ['Recurso Libro', 'Etiqueta simple', 'Foro general', 'Chat'], ans: 'Recurso Libro', fb: 'El editor nativo no replica todos los estilos de Word; el Libro sí.' },
    { prefix: 'P3. ', q: '¿Cuál es el límite temporal estricto del Examen Final Sumativo?', opts: ['45–50 minutos', '10–15 minutos', '20–30 minutos', 'Sin límite'], ans: '45–50 minutos', fb: '20–30 min es para la video-lección; el examen final dura 45–50 min.' }
  ];
  let simOrder = [...SIM_QS];
  function renderSimQs() {
    const strip = document.getElementById('toggleStripP1').checked;
    const container = document.getElementById('simQuestionsList');
    container.innerHTML = simOrder.map((item, idx) => {
      const opts = [...item.opts].sort(() => Math.random() - 0.5);
      return '<div class="sim-q-card"><div class="sim-q-title">' + (strip ? '' : '<span style="color:var(--c-clase);">' + item.prefix + '</span>') + item.q + '</div><div class="sim-opts">' +
        opts.map(o => '<button class="sim-opt" data-q="' + idx + '" data-ans="' + item.ans + '" data-val="' + o + '">' + o + '</button>').join('') +
        '</div><div class="sim-fb" id="simfb-' + idx + '"></div></div>';
    }).join('');
    container.querySelectorAll('.sim-opt').forEach(btn => {
      btn.addEventListener('click', () => {
        const qi = btn.dataset.q;
        const ok = btn.dataset.val === btn.dataset.ans;
        container.querySelectorAll('[data-q="' + qi + '"]').forEach(b => b.classList.remove('correct','incorrect'));
        btn.classList.add(ok ? 'correct' : 'incorrect');
        document.getElementById('simfb-' + qi).textContent = (ok ? '✓ ' : '✗ Respuesta correcta: "' + btn.dataset.ans + '". ') + simOrder[qi].fb;
      });
    });
  }
  document.getElementById('shuffleSimBtn').addEventListener('click', () => {
    simOrder = [...SIM_QS].sort(() => Math.random() - 0.5);
    renderSimQs();
  });
  document.getElementById('toggleStripP1').addEventListener('change', renderSimQs);
  renderSimQs();

  // --- SLIDE 9: Moodle Format Comparator ---
  function renderFormat(fmt) {
    const box = document.getElementById('moodleFormatMock');
    if (fmt === 'secciones') {
      box.innerHTML =
        '<div class="kicker" style="margin-bottom:14px;">Vista: Secciones personalizadas (vertical clásica)</div>' +
        '<div class="sec-row"><strong>Unidad 1 · Fundamentos</strong><span class="mono-tag">1. Clase · 2. Lectura · 3. Práctica</span></div>' +
        '<div class="sec-row"><strong>Unidad 2 · Implementación</strong><span class="mono-tag">1. Clase · 2. Lectura · 3. Práctica</span></div>' +
        '<div class="sec-row"><strong>Unidad 3 · Práctica Integradora</strong><span class="mono-tag">1. Clase · 2. Lectura · 3. Práctica</span></div>' +
        '<div class="sec-row" style="background:#fdf5e4;border-color:#e6c88a;"><strong>🔒 Examen Final Sumativo</strong><span class="mono-tag">Restricción: 60%–70%</span></div>';
    } else {
      box.innerHTML =
        '<div class="kicker" style="margin-bottom:14px;">Vista: Formato de botones (navegación compacta)</div>' +
        '<div class="btn-grid-mock"><div class="moodle-pill active">U1</div><div class="moodle-pill">U2</div><div class="moodle-pill">U3</div><div class="moodle-pill" style="background:#fdf5e4;color:#92400e;border-color:#e6c88a;">🔒 Final</div></div>' +
        '<div class="sec-row"><span>🎬 <strong>1. La Clase</strong> — Video-lección (.mp4, 20–30 min)</span></div>' +
        '<div class="sec-row"><span>📚 <strong>2. La Lectura</strong> — Recurso Libro (Word)</span></div>' +
        '<div class="sec-row"><span>✏️ <strong>3. La Práctica</strong> — Trivia SCORM formativa</span></div>';
    }
  }
  document.querySelectorAll('#formatTabs .tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('#formatTabs .tab-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      renderFormat(btn.dataset.fmt);
    });
  });
  renderFormat('secciones');

  // --- SLIDE 10: Lock Simulator ---
  let threshold = 60;
  let scores = [75, 52, 80];
  function renderLockSim() {
    const sc = document.getElementById('unitSlidersContainer');
    sc.innerHTML = scores.map((val, i) => {
      const ok = val >= threshold;
      const col = ok ? '#177245' : '#c84b29';
      return '<div class="slider-row"><div class="slider-head"><span>Práctica · Unidad ' + (i + 1) + '</span><span class="tabular" style="color:' + col + ';font-family:var(--font-mono);">' + val + '% ' + (ok ? '✓ Aprobado' : '✗ Pendiente') + '</span></div>' +
        '<input type="range" min="0" max="100" value="' + val + '" data-u="' + i + '">' +
        '<div class="bullet-bar"><div class="bullet-fill" style="width:' + val + '%;background:' + col + ';"></div><div class="bullet-target" style="left:' + threshold + '%;"></div></div></div>';
    }).join('');
    sc.querySelectorAll('input[type="range"]').forEach(r => {
      r.addEventListener('input', () => {
        scores[Number(r.dataset.u)] = Number(r.value);
        updateLockCard();
        // Update bar live without recreating input
        const row = r.parentElement;
        const val = Number(r.value);
        const ok = val >= threshold;
        const col = ok ? '#177245' : '#c84b29';
        row.querySelector('.tabular').textContent = val + '% ' + (ok ? '✓ Aprobado' : '✗ Pendiente');
        row.querySelector('.tabular').style.color = col;
        row.querySelector('.bullet-fill').style.width = val + '%';
        row.querySelector('.bullet-fill').style.background = col;
      });
    });
    updateLockCard();
  }
  function updateLockCard() {
    const allOk = scores.every(s => s >= threshold);
    const pending = scores.filter(s => s < threshold).length;
    const card = document.getElementById('lockStatusCard');
    const badge = document.getElementById('lockBadge');
    const head = document.getElementById('lockHeadline');
    const det = document.getElementById('lockDetail');
    const svg = document.getElementById('lockIconSvg');
    if (allOk) {
      card.className = 'card border-practica';
      badge.className = 'badge badge-practica';
      badge.textContent = 'EXAMEN HABILITADO';
      head.textContent = 'Acceso desbloqueado';
      det.textContent = 'Todas las prácticas superan el ' + threshold + '% requerido. El cursante ya puede rendir el Examen Final Sumativo.';
      svg.innerHTML = '<rect x="26" y="54" width="68" height="50" rx="12" fill="#177245"/><path d="M40 54 V34 A20 20 0 0 1 80 34" fill="none" stroke="#177245" stroke-width="10" stroke-linecap="round"/><circle cx="60" cy="79" r="7" fill="#fff"/>';
    } else {
      card.className = 'card border-examen';
      badge.className = 'badge badge-examen';
      badge.textContent = 'EXAMEN BLOQUEADO';
      head.textContent = pending + (pending === 1 ? ' unidad pendiente' : ' unidades pendientes');
      det.textContent = 'El candado visual permanece activo hasta alcanzar ' + threshold + '% en todas las prácticas previas.';
      svg.innerHTML = '<rect x="26" y="54" width="68" height="50" rx="12" fill="#b86e00"/><path d="M40 54 V38 A20 20 0 0 1 80 38 V54" fill="none" stroke="#b86e00" stroke-width="10" stroke-linecap="round"/><circle cx="60" cy="79" r="7" fill="#fff"/>';
    }
  }
  document.getElementById('thr60Btn').addEventListener('click', (e) => {
    threshold = 60; e.target.classList.add('active'); document.getElementById('thr70Btn').classList.remove('active'); renderLockSim();
  });
  document.getElementById('thr70Btn').addEventListener('click', (e) => {
    threshold = 70; e.target.classList.add('active'); document.getElementById('thr60Btn').classList.remove('active'); renderLockSim();
  });
  document.getElementById('presetFailBtn').addEventListener('click', () => { scores = [75, 52, 80]; renderLockSim(); });
  document.getElementById('presetPassBtn').addEventListener('click', () => { scores = [78, 84, 90]; renderLockSim(); });
  renderLockSim();

  // --- SLIDE 11: Moodle Checklist (persistent in localStorage) ---
  const CK_KEY = 'tripartita_checklist_v1';
  let ckState = {};
  try { ckState = JSON.parse(localStorage.getItem(CK_KEY) || '{}'); } catch (e) {}
  let ckFilter = 'Todos';
  function renderChecklist() {
    const list = ckFilter === 'Todos' ? CHECKLIST_ITEMS : CHECKLIST_ITEMS.filter(i => i.group === ckFilter);
    const grid = document.getElementById('checklistGrid');
    grid.innerHTML = list.map(item =>
      '<label class="check-item ' + (ckState[item.id] ? 'done' : '') + '"><input type="checkbox" data-ck="' + item.id + '" ' + (ckState[item.id] ? 'checked' : '') + '><span><strong style="font-family:var(--font-mono);font-size:14px;color:var(--ink-muted);">[' + item.group + ']</strong> ' + item.text + '</span></label>'
    ).join('');
    grid.querySelectorAll('input[type="checkbox"]').forEach(cb => {
      cb.addEventListener('change', () => {
        ckState[cb.dataset.ck] = cb.checked;
        try { localStorage.setItem(CK_KEY, JSON.stringify(ckState)); } catch (e) {}
        cb.parentElement.classList.toggle('done', cb.checked);
        updateCheckProgress();
      });
    });
    updateCheckProgress();
  }
  function updateCheckProgress() {
    const done = CHECKLIST_ITEMS.filter(i => ckState[i.id]).length;
    document.getElementById('checkProgressTxt').textContent = done + ' / ' + CHECKLIST_ITEMS.length + ' verificados';
    document.getElementById('checkProgressBar').style.width = Math.round(done / CHECKLIST_ITEMS.length * 100) + '%';
  }
  document.querySelectorAll('#checkFilters .tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('#checkFilters .tab-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      ckFilter = btn.dataset.grp;
      renderChecklist();
    });
  });
  document.getElementById('clearCheckBtn').addEventListener('click', () => {
    ckState = {}; try { localStorage.removeItem(CK_KEY); } catch (e) {}
    renderChecklist();
  });
  renderChecklist();

  // --- SLIDE 12 (AULA ONLY): Final Trivia Quiz ---
  if (MODE === 'aula') {
    let aqOrder = [];
    let aqIdx = 0;
    let aqCorrect = 0;
    let aqAnswered = 0;
    function startAulaQuiz() {
      aqOrder = [...AULA_QUIZ_ITEMS].sort(() => Math.random() - 0.5);
      aqIdx = 0; aqCorrect = 0; aqAnswered = 0;
      renderAulaQuiz();
    }
    function renderAulaQuiz() {
      const box = document.getElementById('aulaQuizBox');
      const scoreEl = document.getElementById('aulaQuizScore');
      scoreEl.textContent = aqCorrect + ' aciertos / ' + aqAnswered + ' de ' + aqOrder.length;
      if (aqIdx >= aqOrder.length) {
        const pct = Math.round((aqCorrect / aqOrder.length) * 100);
        const passed = pct >= 60;
        box.innerHTML =
          '<span class="badge ' + (passed ? 'badge-practica' : 'badge-examen') + '">' + (passed ? 'Umbral superado (' + pct + '%)' : 'Seguí practicando (' + pct + '%)') + '</span>' +
          '<h3 style="color:#fff;font-size:36px;margin:14px 0;">Completaste la trivia: ' + aqCorrect + ' / ' + aqOrder.length + '</h3>' +
          '<p style="color:#cbd5e1;font-size:21px;margin:0;">Podés reintentar con el orden aleatorio para reforzar los conceptos clave.</p>';
        return;
      }
      const item = aqOrder[aqIdx];
      const opts = item.options.map((t, i) => ({ t, ok: i === item.answer })).sort(() => Math.random() - 0.5);
      box.innerHTML =
        '<div style="font-family:var(--font-mono);font-size:15px;color:#94a3b8;margin-bottom:10px;">REACTIVO EN ORDEN ALEATORIO · ' + (aqIdx + 1) + ' DE ' + aqOrder.length + '</div>' +
        '<div style="font-size:25px;font-weight:700;color:#fff;margin-bottom:20px;line-height:1.35;">' + item.q + '</div>' +
        opts.map((o, i) => '<button class="aq-opt" data-ok="' + (o.ok ? '1' : '0') + '">' + o.t + '</button>').join('') +
        '<div id="aqFb" style="min-height:36px;font-size:19px;margin-top:10px;color:#e2e8f0;"></div>' +
        '<button class="btn-outline-light" id="aqNextBtn" style="margin-top:10px;display:none;">Siguiente →</button>';
      let locked = false;
      box.querySelectorAll('.aq-opt').forEach(btn => {
        btn.addEventListener('click', () => {
          if (locked) return;
          locked = true; aqAnswered++;
          const ok = btn.dataset.ok === '1';
          if (ok) aqCorrect++;
          btn.classList.add(ok ? 'ok' : 'err');
          if (!ok) box.querySelector('[data-ok="1"]').classList.add('ok');
          document.getElementById('aqFb').textContent = ok ? '✓ ' + item.fbOk : '✗ ' + item.fbErr;
          scoreEl.textContent = aqCorrect + ' aciertos / ' + aqAnswered + ' de ' + aqOrder.length;
          document.getElementById('aqNextBtn').style.display = 'inline-block';
        });
      });
      document.getElementById('aqNextBtn').addEventListener('click', () => { aqIdx++; renderAulaQuiz(); });
    }
    document.getElementById('resetAulaQuizBtn').addEventListener('click', startAulaQuiz);
    startAulaQuiz();
  }

  // Init
  updateExploreUI();
  showSlide(0);
})();
</script>
</body>
</html>`;
}

// Generar ambas versiones
const outAula = path.join(ROOT, 'presentacion-estructura-tripartita-aula.html');
const outVideo = path.join(ROOT, 'presentacion-estructura-tripartita-video.html');

fs.writeFileSync(outAula, buildHtml('aula'), 'utf8');
fs.writeFileSync(outVideo, buildHtml('video'), 'utf8');

console.log('Generada versión AULA :', outAula, '(' + fs.statSync(outAula).size + ' bytes)');
console.log('Generada versión VIDEO:', outVideo, '(' + fs.statSync(outVideo).size + ' bytes)');
