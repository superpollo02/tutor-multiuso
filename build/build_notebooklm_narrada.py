import asyncio
import base64
import io
import json
from pathlib import Path

import edge_tts
from PIL import Image

VOICE = "es-AR-ElenaNeural"
OUT_HTML = Path("presentacion-notebooklm-narrada.html")
CACHE_DIR = Path("build/audio_cache/notebooklm")
CACHE_DIR.mkdir(parents=True, exist_ok=True)

LOGO_BANNER_SRC = Path(
    r"C:\Users\mfischer\.gemini\antigravity\brain\c42fc5a6-3970-46dc-a535-0359d383ec00\.user_uploaded\media_1798477590556_9809809f.jpg"
)
SOCIAL_BANNER_SRC = Path(
    r"C:\Users\mfischer\.gemini\antigravity\brain\c42fc5a6-3970-46dc-a535-0359d383ec00\.user_uploaded\media_1798477584030_38665d56.jpg"
)


def image_to_data_uri(path: Path, max_dim: int = 1200, quality: int = 82) -> str:
    img = Image.open(path)
    if img.mode in ("RGBA", "LA", "P"):
        bg = Image.new("RGB", img.size, (255, 255, 255))
        if img.mode == "P":
            img = img.convert("RGBA")
        bg.paste(img, mask=img.split()[-1] if "A" in img.mode else None)
        img = bg
    else:
        img = img.convert("RGB")
    w, h = img.size
    if max(w, h) > max_dim:
        scale = max_dim / max(w, h)
        img = img.resize((int(w * scale), int(h * scale)), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=quality, optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}"


SLIDES = [
    {
        "id": 1,
        "badge": "01 · PORTADA",
        "index_title": "Google NotebookLM para docentes",
        "title": "Google NotebookLM para Docentes",
        "subtitle": "Cómo organizar tus materiales, hacer mejores preguntas y crear recursos de clase listos en minutos",
        "layout": "cover",
        "narration": (
            "¡Hola! Qué bueno que te sumes. En esta presentación vamos a recorrer, paso a paso y sin vueltas, "
            "cómo usar Google NotebookLM en el día a día de la escuela secundaria. "
            "Vamos a ver tres bloques prácticos: cómo centralizar y ordenar tus materiales, cómo extraer y adaptar "
            "información con buenas preguntas, y qué recursos listos podés generar desde el panel Studio para llevar directo al aula."
        ),
        "highlights": [
            ("Parte 1 · Organización", "Centralizar y ordenar tus fuentes en un espacio cerrado y confiable."),
            ("Parte 2 · Prompting", "Transcribir videos, audios y adaptar textos a tus objetivos de clase."),
            ("Parte 3 · Studio", "Generar guías, flashcards, cuestionarios y podcasts en un clic."),
        ],
    },
    {
        "id": 2,
        "badge": "02 · PARTE 1 · FUNDAMENTOS",
        "index_title": "Contexto cerrado y Google Drive",
        "title": "Un asistente que solo lee tus fuentes",
        "subtitle": "A diferencia de un chatbot abierto, trabaja únicamente con lo que vos cargás en cada cuaderno",
        "layout": "two_col",
        "narration": (
            "Lo primero que cambia las reglas del juego es que NotebookLM funciona en contexto cerrado, una técnica llamada RAG. "
            "No busca en internet ni mezcla temas de otros cuadernos: lee exclusivamente los apuntes, PDFs o clases que vos subiste. "
            "Por eso alucina muchísimo menos y cada respuesta trae citas con el pasaje exacto de origen. "
            "Además, si vinculás tus archivos de Google Drive, como Docs, Slides o Sheets, se actualizan solos cada vez que editás el original. "
            "Solo tené cuidado: si le quitás el permiso a un archivo en Drive, deja de leerse aunque siga ocupando lugar en el cuaderno."
        ),
        "cards": [
            (
                "Contexto cerrado (RAG)",
                "Lee solo tus fuentes cargadas en ese cuaderno.",
                "No navega por internet ni cruza información con otros cursos. Eso reduce al mínimo los errores inventados y te permite trabajar con total tranquilidad."
            ),
            (
                "Citas verificables",
                "Cada respuesta señala el pasaje exacto de origen.",
                "Con un clic podés chequear de qué PDF, apunte o diapositiva salió la idea, algo ideal para validar datos antes de llevarlos al curso."
            ),
            (
                "Sincronización en vivo con Drive",
                "Vinculá Docs, Slides y Sheets desde Google Drive.",
                "Cuando modificás el archivo original en Drive, NotebookLM refleja los cambios automáticamente sin volver a subir nada."
            ),
            (
                "Ojo con los permisos",
                "Si revocás el acceso, deja de leerse.",
                "Un archivo sin permiso en Drive queda ilegible pero sigue descontando cupo en el límite del cuaderno. Conviene eliminarlo si ya no lo usás."
            ),
        ],
    },
    {
        "id": 3,
        "badge": "03 · PARTE 1 · CONFIGURACIÓN",
        "index_title": "Límites y curaduría inicial",
        "title": "Empezá chico, pero bien elegido",
        "subtitle": "Entrá en notebooklm.google y creá un cuaderno separado por curso o unidad",
        "layout": "stats_cards",
        "narration": (
            "Para arrancar, entrás a notebooklm punto google con tu cuenta de Google. Si usás una cuenta escolar o institucional, "
            "puede que el área de sistemas tenga que habilitarla antes. "
            "En el plan gratuito tenés hasta cien cuadernos, cincuenta fuentes por cuaderno y quinientas mil palabras o doscientos megabytes por archivo. "
            "Los planes pagos amplían ese cupo a cien, trescientas o hasta quinientas o seiscientas fuentes. "
            "Pero la clave pedagógica no es llenar todo de golpe: conviene empezar con cinco a diez fuentes esenciales, "
            "priorizar textos originales y evitar archivos repetidos. Diez fuentes bien elegidas rinden mucho más que cuarenta duplicadas."
        ),
        "stats": [
            ("100", "cuadernos", "Plan gratuito"),
            ("50", "fuentes / cuaderno", "Pagos: 100 a 600"),
            ("500k", "palabras / archivo", "o hasta 200 MB"),
            ("1M", "tokens de contexto", "Lectura simultánea"),
        ],
        "cards": [
            (
                "Carga gradual (5 a 10 fuentes)",
                "Subir 50 documentos de una sola vez diluye el foco.",
                "Empezá por lo esencial de tu unidad y sumá bibliografía solo cuando detectes un vacío concreto en las respuestas."
            ),
            (
                "Fuentes primarias y cero duplicados",
                "Textos originales superan a resúmenes secundarios.",
                "No cargues el mismo apunte dos veces en distintos formatos: la información repetida sesga el peso que la IA le da al tema."
            ),
            (
                "Documentos bien estructurados",
                "Encabezados claros dan síntesis mucho más precisas.",
                "Si tu apunte tiene títulos y subtítulos ordenados, NotebookLM entiende mejor la jerarquía de ideas que frente a un bloque de texto corrido."
            ),
        ],
    },
    {
        "id": 4,
        "badge": "04 · PARTE 1 · ORDEN",
        "index_title": "Source Pinning y Colecciones",
        "title": "Cómo ordenar y enfocar tus materias",
        "subtitle": "Acotá cada consulta al tema justo y mantené tus cuadernos prolijos todo el año",
        "layout": "cards_example",
        "narration": (
            "Cuando ya tenés varias unidades cargadas, el truco estrella es el fijado selectivo de fuentes, llamado Source Pinning. "
            "Con las casillas de verificación elegís qué archivos lee la IA en cada pregunta, así no mezclás temas de distintas clases. "
            "Y como NotebookLM todavía no tiene carpetas anidadas, conviene combinar tres hábitos simples: "
            "usar Colecciones, marcar con estrella los cuadernos activos y nombrarlos con prefijos claros, por ejemplo CURSO dos puntos o DONE guion para archivar los que ya cerraste."
        ),
        "cards": [
            (
                "Fijado selectivo (Source Pinning)",
                "Tildá o destildá fuentes en cada pregunta.",
                "Te permite trabajar una sola unidad, un trabajo práctico o una clase puntual sin mezclar conceptos de otros materiales del mismo cuaderno."
            ),
            (
                "Colecciones y estrella",
                "Agrupá tus cuadernos sin carpetas anidadas.",
                "Las Colecciones ordenan por materia o año, y la estrella deja arriba de todo los cuadernos que estás usando esta semana."
            ),
            (
                "Prefijos estandarizados",
                "Usá etiquetas simples para encontrar todo rápido.",
                "Ejemplo práctico: «CURSO: 4°A Historia», fechas de entrega o «DONE —» al principio del nombre cuando terminás el cuatrimestre."
            ),
        ],
        "visual_mock": {
            "heading": "Ejemplo de organización real",
            "items": [
                ("★", "CURSO: 3°B Biología — Célula", "5 fuentes · Activo", True),
                ("★", "CURSO: 5°A Lengua — Argumentación", "8 fuentes · Activo", True),
                ("☆", "2026 · Taller Proyecto ESI", "4 fuentes · Revisión", False),
                ("✓", "DONE — 2°A Geografía Unidad 1", "6 fuentes · Archivado", False),
            ],
        },
    },
    {
        "id": 5,
        "badge": "05 · PARTE 1 · ANÁLISIS",
        "index_title": "Análisis en 4 pasadas",
        "title": "El método de las cuatro pasadas",
        "subtitle": "Usá la Guía del cuaderno y auditá tu material paso a paso, sin saturar una sola sesión",
        "layout": "four_pass",
        "narration": (
            "Apenas cargás tus fuentes, NotebookLM arma la Guía del cuaderno, una vista panorámica que resume los temas clave y sugiere preguntas. "
            "Para exprimir tus materiales sin marearte, podés seguir el método de análisis en cuatro pasadas. "
            "Primero, orientación: mirás la guía e identificás los ejes centrales. Segundo, profundización: fijás las fuentes de un tema y hacés preguntas concretas. "
            "Tercero, síntesis: cruzás argumentos entre autores o clases. Y cuarto, detección de vacíos: le preguntás qué aspectos clave no están cubiertos para saber qué bibliografía te falta sumar. "
            "Y si trabajás posturas enfrentadas, juntalas en un cuaderno de comparación para evaluar ventajas, desventajas y evidencias."
        ),
        "steps": [
            ("1", "Orientación", "Revisar la Guía del cuaderno y detectar los ejes temáticos principales.", "Ideal al inicio del cuatrimestre para ver de un vistazo qué cubre tu programa."),
            ("2", "Profundización", "Fijar solo las fuentes del tema y formular preguntas específicas.", "Usá el Source Pinning para que la respuesta no se disperse en otros capítulos."),
            ("3", "Síntesis", "Contrastar argumentos y evidencias transversales entre tus fuentes.", "Pedí similitudes, diferencias y ejemplos concretos para usar en clase."),
            ("4", "Detección de vacíos", "Consultar qué falta cubrir en tus documentos actuales.", "Te ayuda a decidir con criterio qué lectura, video o actividad agregar."),
        ],
        "callout": "Tip extra: usá cuadernos de comparación cuando tenés dos enfoques o bibliografías opuestas para analizar fortalezas y debilidades lado a lado.",
    },
    {
        "id": 6,
        "badge": "06 · PARTE 2 · AUDIOVISUAL",
        "index_title": "Videos de YouTube y audios",
        "title": "Convertí videos y audios en texto de trabajo",
        "subtitle": "Rescatá ideas de conferencias, tutoriales o clases grabadas sin volver a escuchar todo",
        "layout": "two_col_accent",
        "narration": (
            "Entramos en la segunda parte: prompting y extracción de contenidos. "
            "Si pegás un enlace público de YouTube que tenga subtítulos, automáticos o humanos, NotebookLM extrae toda la transcripción como texto buscable, "
            "guarda título, canal y descripción, y te da citas con marcas de tiempo exactas para saltar al minuto justo. "
            "Eso sí: no lee diapositivas ni gráficos mudos sin narración, ni procesa videos privados o sin subtítulos. "
            "Y con tus propios archivos de audio —MP3, WAV o M4A de hasta doscientos megabytes— transcribe automáticamente para transformar clases grabadas o entrevistas en apuntes reutilizables."
        ),
        "cards": [
            (
                "Videos de YouTube",
                "URL pública + subtítulos = transcripción completa.",
                "Captura título, canal y descripción como metadatos, y arma citas con marcas de tiempo para ir directo al minuto donde se explicó cada concepto."
            ),
            (
                "Limitaciones del video",
                "No ve gráficos ni diapositivas sin narración.",
                "Tampoco procesa videos privados, transmisiones en vivo ni materiales sin subtítulos. Si el docente solo muestra un esquema sin leerlo, esa info no aparece."
            ),
            (
                "Archivos de audio",
                "MP3, WAV o M4A hasta 200 MB.",
                "Subís una clase grabada, un podcast educativo o una entrevista y se transcribe sola. Buscás conceptos al instante sin reescuchar toda la grabación."
            ),
        ],
    },
    {
        "id": 7,
        "badge": "07 · PARTE 2 · FORMATOS",
        "index_title": "Cómo lee cada tipo de archivo",
        "title": "Qué esperar según el formato que subís",
        "subtitle": "Cada archivo tiene sus fortalezas y pequeños puntos de falla que conviene anticipar",
        "layout": "table",
        "narration": (
            "No todos los archivos se leen igual de bien. En esta tabla tenés el mapa rápido. "
            "Lo mejor es Google Workspace: Docs, Slides y Sheets se extraen con calidad excelente y se actualizan solos desde Drive. "
            "Los documentos estáticos como PDF, Word, PowerPoint, texto o ePub funcionan muy bien hasta quinientas mil palabras o doscientos megabytes, siempre que el PDF tenga texto seleccionable. "
            "Si está escaneado como foto o lleno de gráficos complejos, solo lee las etiquetas de texto. "
            "Además, ahora suma reconocimiento de texto para imágenes y lectura directa de archivos CSV. "
            "Por último, las páginas web públicas funcionan bien, pero fallan ante paywalls, contraseñas o sitios pesados: en ese caso guardá la página como PDF o pegá el texto."
        ),
        "rows": [
            ("Google Workspace", "Docs, Slides, Sheets", "Excelente · Sincronizado", "500k palabras / 100 slides / 100k tokens"),
            ("Documentos estáticos", "PDF, DOCX, PPTX, TXT, MD, ePub", "Muy buena (con texto)", "PDF escaneado o gráficos complejos se degradan"),
            ("Imágenes y datos", "JPG, PNG, GIF · CSV", "Buena (OCR / directa)", "Lee texto en imágenes y tablas estructuradas"),
            ("Páginas web (URLs)", "Sitios públicos", "Solo texto público", "Falla con paywalls, login o JS pesado → usar PDF"),
        ],
        "cards": [
            (
                "Tip si una web falla",
                "Guardala como PDF o pegá el texto.",
                "Si el artículo tiene muro de pago, contraseña o mucho contenido dinámico, la URL suele importarse en blanco. Copiar el texto lo resuelve en segundos."
            ),
            (
                "Tip para gráficos complejos",
                "Agregá una breve descripción textual.",
                "Como la IA lee las etiquetas pero no interpreta el dibujo del diagrama, sumar dos líneas explicando qué muestra la figura mejora mucho la calidad."
            ),
        ],
    },
    {
        "id": 8,
        "badge": "08 · PARTE 2 · PROMPTING",
        "index_title": "Prompting dirigido y plantillas",
        "title": "Pedí exactamente lo que tu curso necesita",
        "subtitle": "El chat ahora admite hasta 10.000 caracteres y guarda tu historial entre sesiones",
        "layout": "three_cards_prompt",
        "narration": (
            "En vez de depender solo de los botones genéricos, hoy podés escribir instrucciones largas y precisas en el chat: "
            "el límite pasó de quinientos a diez mil caracteres, y encima la conversación queda guardada entre sesiones. "
            "Un recurso muy práctico son las Notas Plantilla: creás una nota con la estructura fija que querés repetir —por ejemplo idea central, evidencia citada, limitaciones y actividad en el aula— y la fijás como referencia. "
            "Y cuando actualizás tus apuntes en Drive, volvés a correr la cuarta pasada de vacíos y regenerás todo sin rehacer el cuaderno. "
            "Si además usás Moodle, después podés llevar esas salidas a cuestionarios GIFT, XML, Libros o paquetes SCORM."
        ),
        "cards": [
            (
                "Chat ampliado (10.000 caracteres)",
                "Antes el límite era 500 caracteres.",
                "Ahora podés acotar capítulos puntuales, pedir nivel de secundaria, ejemplos cotidianos o enfocar la guía en un debate metodológico. Y el historial persiste."
            ),
            (
                "Notas Plantilla (Template Notes)",
                "Un mismo molde didáctico para todas tus salidas.",
                "Armá una nota con tus secciones fijas (idea central, evidencia, limitaciones, aplicación práctica) y fijala como guía para mantener coherencia en cada unidad."
            ),
            (
                "Actualización e integración Moodle",
                "Editás en Drive y regenerás sin empezar de cero.",
                "Sumá la detección de vacíos para mantener viva tu cátedra. Luego podés adaptar las salidas textuales a bancos GIFT/XML o recursos Libro y SCORM en Moodle."
            ),
        ],
        "prompt_demo": "Ejemplo de instrucción: «Con las fuentes marcadas, armá una guía para 4° año sobre [tema] en 4 bloques: idea central, ejemplo cotidiano, cita textual del apunte y 2 preguntas para debatir en grupo.»",
    },
    {
        "id": 9,
        "badge": "09 · PARTE 3 · PANEL STUDIO",
        "index_title": "Recursos listos en el panel Studio",
        "title": "Panel Studio: materiales listos en un clic",
        "subtitle": "Cruzá grabaciones, apuntes y bibliografía para producir recursos de clase en minutos",
        "layout": "studio_grid",
        "narration": (
            "Llegamos a la tercera parte: el panel Studio, donde NotebookLM transforma todas tus fuentes en materiales listos para compartir. "
            "Podés generar guías de estudio, glosarios y flashcards exportables a CSV, documentos ejecutivos o Briefing Docs, preguntas frecuentes y tablas de contenido. "
            "Para lo visual tenés mapas mentales, líneas de tiempo e infografías configurables. "
            "Para evaluar y presentar: cuestionarios Quiz a medida, presentaciones exportables a PowerPoint y PDF, y tablas de datos que van directo a Google Sheets. "
            "Y en multimedia, Audio Overviews tipo podcast con dos voces —incluso en modo interactivo— y Video Overviews descargables. "
            "Solo tené presente el límite actual: no hay exportación masiva automática ni descarga nativa directa de cuestionarios o historiales completos de chat."
        ),
        "cards": [
            (
                "Estudio y repaso",
                "Guías de estudio, glosarios y Flashcards.",
                "Las flashcards crean pares de pregunta y respuesta ideales para vocabulario clave y se exportan directo a formato CSV."
            ),
            (
                "Síntesis para orientar",
                "Briefing Docs, FAQ y Tablas de contenido.",
                "Muy útiles cuando una unidad junta muchos textos distintos y querés darle al estudiante un mapa claro desde el primer día."
            ),
            (
                "Esquemas visuales",
                "Mapas mentales, líneas de tiempo e infografías.",
                "Las infografías permiten configurar idioma, orientación, nivel de detalle y contexto extra desde el prompt."
            ),
            (
                "Evaluación y presentaciones",
                "Quiz, Slide Decks y Data Tables.",
                "Ajustás cantidad y dificultad del Quiz. Las diapositivas se exportan a PPTX o PDF, y las tablas comparativas directo a Google Sheets."
            ),
            (
                "Audio y Video Overviews",
                "Podcast entre dos anfitriones y resúmenes en video.",
                "Podés guiar el enfoque o la duración del podcast con un prompt previo e incluso intervenir en modo interactivo. Los videos se descargan uno por uno."
            ),
            (
                "Límites de exportación",
                "Qué sale directo y qué hay que copiar.",
                "Reportes y notas → Google Docs · Tablas → Google Sheets · Flashcards → CSV. No hay exportación masiva automática ni descarga nativa de Quiz o chats completos."
            ),
        ],
    },
    {
        "id": 10,
        "badge": "10 · REPASO Y CIERRE",
        "index_title": "Micro-quiz y cierre EDUC·AI",
        "title": "Comprobá lo que te llevás",
        "subtitle": "Tres preguntas rápidas para fijar las ideas clave antes de armar tu primer cuaderno",
        "layout": "quiz_close",
        "narration": (
            "Para cerrar, te dejo un micro-quiz rápido de tres preguntas para repasar lo más importante de Google NotebookLM. "
            "Hacé clic en la opción que creas correcta y vas a ver la explicación al instante. "
            "Recordá empezar con pocas fuentes bien elegidas, usar las casillas de Source Pinning y probar el panel Studio en tu próxima unidad. "
            "Y si querés seguir explorando herramientas de inteligencia artificial educativa, encontranos en las redes de EDUC AI. ¡Éxitos con tus clases!"
        ),
        "quiz": [
            {
                "q": "1. ¿Por qué NotebookLM reduce el riesgo de alucinaciones?",
                "options": [
                    "Porque busca la respuesta en toda la web en tiempo real",
                    "Porque trabaja en contexto cerrado leyendo solo tus fuentes cargadas",
                    "Porque mezcla los datos de todos tus cuadernos a la vez",
                ],
                "correct": 1,
                "feedback": "Exacto: opera en contexto cerrado (RAG), sin internet y sin cruzar cuadernos, y cita el pasaje exacto de origen.",
            },
            {
                "q": "2. ¿Qué conviene hacer al empezar un cuaderno nuevo en el plan gratuito?",
                "options": [
                    "Cargar 50 documentos de una vez para no olvidarse nada",
                    "Subir copias repetidas del mismo apunte en distintos formatos",
                    "Empezar con 5 a 10 fuentes esenciales y sumar si detectás vacíos",
                ],
                "correct": 2,
                "feedback": "Muy bien: cargar todo de golpe diluye el foco y los duplicados sesgan las respuestas.",
            },
            {
                "q": "3. ¿Cuál de estos recursos de Studio se exporta directamente a CSV?",
                "options": [
                    "Las Flashcards",
                    "Los cuestionarios (Quiz) completos",
                    "El historial completo del chat",
                ],
                "correct": 0,
                "feedback": "Correcto: las Flashcards van a CSV, las tablas a Google Sheets y los reportes a Google Docs.",
            },
        ],
    },
]


async def synth_all() -> dict[int, str]:
    audio_map: dict[int, str] = {}
    for s in SLIDES:
        mp3_path = CACHE_DIR / f"slide_{s['id']:02d}.mp3"
        if not mp3_path.exists():
            comm = edge_tts.Communicate(s["narration"], VOICE)
            await comm.save(str(mp3_path))
        b64 = base64.b64encode(mp3_path.read_bytes()).decode("ascii")
        audio_map[s["id"]] = f"data:audio/mpeg;base64,{b64}"
    return audio_map


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def render_card(title: str, short: str, detail: str, delay_ms: int, accent_cls: str = "") -> str:
    return f"""        <div class="card {accent_cls}" style="--d:{delay_ms}ms" tabindex="0" role="button" data-title="{esc(title)}" data-detail="{esc(detail)}">
          <div class="card-top">
            <h3>{esc(title)}</h3>
            <span class="drill-hint">+ Ver más</span>
          </div>
          <p>{esc(short)}</p>
        </div>"""


def build_section_inner(s: dict, logo_uri: str, social_uri: str) -> str:
    layout = s["layout"]
    if layout == "cover":
        hl_html = "\n".join(
            f"""          <div class="cover-pill" style="--d:{180 + i * 110}ms">
            <strong>{esc(t)}</strong>
            <span>{esc(d)}</span>
          </div>"""
            for i, (t, d) in enumerate(s["highlights"])
        )
        return f"""      <div class="cover-grid">
        <div class="cover-left">
          <span class="badge anim-pop">{esc(s['badge'])}</span>
          <h1 class="cover-title">{esc(s['title'])}</h1>
          <p class="cover-sub">{esc(s['subtitle'])}</p>
          <div class="cover-pills">
{hl_html}
          </div>
        </div>
        <div class="cover-right anim-float-in">
          <div class="brand-frame">
            <img src="{logo_uri}" alt="EDUC·AI Innovación Educativa impulsada por IA Generativa" class="brand-img" />
          </div>
          <div class="cover-meta">
            <span>Nivel medio / secundario</span>
            <span>·</span>
            <span>10 diapositivas narradas</span>
            <span>·</span>
            <span>100% offline</span>
          </div>
        </div>
      </div>"""

    header = f"""      <div class="slide-header">
        <div class="header-left">
          <span class="badge anim-pop">{esc(s['badge'])}</span>
          <h1>{esc(s['title'])}</h1>
          <p class="subtitle">{esc(s['subtitle'])}</p>
        </div>
        <div class="brand-chip" title="EDUC·AI">
          <img src="{logo_uri}" alt="EDUC·AI" />
        </div>
      </div>"""

    if layout == "two_col":
        cards = "\n".join(
            render_card(t, sh, dt, i * 90, "accent-ochre" if i >= 2 else "")
            for i, (t, sh, dt) in enumerate(s["cards"])
        )
        return f"""{header}
      <div class="grid-2">
{cards}
      </div>"""

    if layout == "stats_cards":
        stats_html = "\n".join(
            f"""        <div class="stat-box" style="--d:{i * 80}ms">
          <div class="stat-num">{esc(num)}</div>
          <div class="stat-label">{esc(lbl)}</div>
          <div class="stat-note">{esc(note)}</div>
        </div>"""
            for i, (num, lbl, note) in enumerate(s["stats"])
        )
        cards = "\n".join(
            render_card(t, sh, dt, 220 + i * 90)
            for i, (t, sh, dt) in enumerate(s["cards"])
        )
        return f"""{header}
      <div class="stats-row">
{stats_html}
      </div>
      <div class="grid-3">
{cards}
      </div>"""

    if layout == "cards_example":
        cards = "\n".join(
            render_card(t, sh, dt, i * 90)
            for i, (t, sh, dt) in enumerate(s["cards"])
        )
        mock_items = "\n".join(
            f"""          <div class="mock-row {'active' if act else 'muted'}" style="--d:{260 + i * 80}ms">
            <span class="mock-icon">{esc(ic)}</span>
            <span class="mock-name">{esc(nm)}</span>
            <span class="mock-tag">{esc(tg)}</span>
          </div>"""
            for i, (ic, nm, tg, act) in enumerate(s["visual_mock"]["items"])
        )
        return f"""{header}
      <div class="split-2">
        <div class="stack-cards">
{cards}
        </div>
        <div class="mock-panel">
          <div class="mock-title">{esc(s['visual_mock']['heading'])}</div>
          <div class="mock-list">
{mock_items}
          </div>
          <div class="mock-hint">Consejo: usá las casillas de Source Pinning dentro de cada cuaderno para activar solo las fuentes de la clase.</div>
        </div>
      </div>"""

    if layout == "four_pass":
        steps_html = "\n".join(
            f"""        <div class="step-card" style="--d:{i * 100}ms" tabindex="0" role="button" data-title="Pasada {esc(num)}: {esc(t)}" data-detail="{esc(dt)}">
          <div class="step-num">{esc(num)}</div>
          <h3>{esc(t)}</h3>
          <p>{esc(sh)}</p>
          <span class="drill-hint">+ Ver ejemplo</span>
        </div>"""
            for i, (num, t, sh, dt) in enumerate(s["steps"])
        )
        return f"""{header}
      <div class="flow-svg-wrap">
        <svg viewBox="0 0 1200 54" class="flow-line" aria-hidden="true">
          <line x1="80" y1="27" x2="1120" y2="27" stroke="#3F5E4D" stroke-width="4" stroke-dasharray="10 8" />
          <polygon points="1120,17 1144,27 1120,37" fill="#B45309" />
        </svg>
      </div>
      <div class="grid-4">
{steps_html}
      </div>
      <div class="callout-bar">{esc(s['callout'])}</div>"""

    if layout == "two_col_accent":
        cards = "\n".join(
            render_card(t, sh, dt, i * 100, "accent-ochre" if i == 1 else "")
            for i, (t, sh, dt) in enumerate(s["cards"])
        )
        return f"""{header}
      <div class="grid-3 tall-cards">
{cards}
      </div>
      <div class="mini-legend">
        <span><strong class="dot-green">●</strong> Funciona automático: YouTube público con subtítulos · MP3 / WAV / M4A (hasta 200 MB)</span>
        <span><strong class="dot-ochre">●</strong> No procesa: contenido visual sin narración · videos privados · transmisiones sin subtítulos</span>
      </div>"""

    if layout == "table":
        rows_html = "\n".join(
            f"""          <tr style="--d:{i * 80}ms">
            <td><strong>{esc(c1)}</strong></td>
            <td>{esc(c2)}</td>
            <td><span class="tbl-pill">{esc(c3)}</span></td>
            <td>{esc(c4)}</td>
          </tr>"""
            for i, (c1, c2, c3, c4) in enumerate(s["rows"])
        )
        cards = "\n".join(
            render_card(t, sh, dt, 260 + i * 100, "accent-ochre")
            for i, (t, sh, dt) in enumerate(s["cards"])
        )
        return f"""{header}
      <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr>
              <th>Categoría</th>
              <th>Formatos</th>
              <th>Calidad</th>
              <th>Límites / Puntos de falla</th>
            </tr>
          </thead>
          <tbody>
{rows_html}
          </tbody>
        </table>
      </div>
      <div class="grid-2 compact-top">
{cards}
      </div>"""

    if layout == "three_cards_prompt":
        cards = "\n".join(
            render_card(t, sh, dt, i * 95)
            for i, (t, sh, dt) in enumerate(s["cards"])
        )
        return f"""{header}
      <div class="grid-3">
{cards}
      </div>
      <div class="prompt-box">
        <div class="prompt-tag">PROMPT MODELO</div>
        <p>{esc(s['prompt_demo'])}</p>
      </div>"""

    if layout == "studio_grid":
        cards = "\n".join(
            render_card(t, sh, dt, i * 70, "accent-ochre" if i == 5 else "")
            for i, (t, sh, dt) in enumerate(s["cards"])
        )
        return f"""{header}
      <div class="grid-3 studio-cards">
{cards}
      </div>"""

    if layout == "quiz_close":
        q_html = []
        for qi, q in enumerate(s["quiz"]):
            opts = "\n".join(
                f"""            <button class="q-opt" data-qi="{qi}" data-oi="{oi}">{esc(op)}</button>"""
                for oi, op in enumerate(q["options"])
            )
            q_html.append(
                f"""        <div class="q-card" style="--d:{qi * 100}ms" data-correct="{q['correct']}" data-feedback="{esc(q['feedback'])}">
          <div class="q-text">{esc(q['q'])}</div>
          <div class="q-opts">
{opts}
          </div>
          <div class="q-feedback" aria-live="polite"></div>
        </div>"""
            )
        return f"""{header}
      <div class="quiz-layout">
        <div class="quiz-col">
{chr(10).join(q_html)}
        </div>
        <div class="close-col">
          <div class="close-brand-card">
            <img src="{logo_uri}" alt="EDUC·AI" class="close-logo-img" />
            <div class="close-msg">
              <h3>¡Gracias por sumarte!</h3>
              <p>Probá tu primer cuaderno hoy con 5 a 10 fuentes de tu materia.</p>
            </div>
            <img src="{social_uri}" alt="Redes sociales EDUC·AI: @Educ_AI, instagram/educaailatam, linkedin.com/in/educaailatam" class="social-img" />
          </div>
        </div>
      </div>"""

    return header


def build_html(audio_map: dict[int, str], logo_uri: str, social_uri: str) -> str:
    sections_html = []
    index_items = []
    for idx, s in enumerate(SLIDES):
        active = "active" if idx == 0 else ""
        inner = build_section_inner(s, logo_uri, social_uri)
        sections_html.append(
            f"""    <section class="slide {active}" data-index="{idx}" aria-label="{esc(s['index_title'])}">
{inner}
    </section>"""
        )
        index_items.append(
            f'        <button class="idx-item" data-go="{idx}"><strong>{s["id"]:02d}</strong><span>{esc(s["index_title"])}</span></button>'
        )

    narrations_json = json.dumps([s["narration"] for s in SLIDES], ensure_ascii=False)
    titles_json = json.dumps([s["index_title"] for s in SLIDES], ensure_ascii=False)
    audio_json = json.dumps([audio_map[s["id"]] for s in SLIDES])

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Google NotebookLM para Docentes · EDUC·AI</title>
<style>
  :root {{
    --bg: #F3F5F0;
    --surface: #FAFAF7;
    --surface-2: #E9EEE5;
    --text: #1C2B23;
    --muted: #4C5F54;
    --accent: #3F5E4D;
    --accent-2: #B45309;
    --accent-2-soft: #FEF3C7;
    --border: #CFD8C9;
    --shadow: 0 12px 30px rgba(28, 43, 35, 0.08);
    --radius: 20px;
    --font: 'Segoe UI', system-ui, -apple-system, sans-serif;
  }}

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 100%;
    height: 100%;
    background: #1A241E;
    font-family: var(--font);
    overflow: hidden;
    color: var(--text);
  }}

  .viewport {{
    width: 100vw;
    height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
  }}

  .stage {{
    width: 1920px;
    height: 1080px;
    background:
      radial-gradient(circle at 90% 8%, rgba(180, 83, 9, 0.08), transparent 34%),
      radial-gradient(circle at 8% 92%, rgba(63, 94, 77, 0.11), transparent 38%),
      var(--bg);
    position: relative;
    overflow: hidden;
    transform-origin: center center;
    box-shadow: 0 30px 90px rgba(0,0,0,0.45);
  }}

  /* Decorative subtle organic grid */
  .stage::before {{
    content: "";
    position: absolute;
    inset: 0;
    background-image: radial-gradient(rgba(63,94,77,0.09) 1.2px, transparent 1.2px);
    background-size: 36px 36px;
    pointer-events: none;
  }}

  .slide {{
    position: absolute;
    inset: 0;
    padding: 58px 86px 118px 86px;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    visibility: hidden;
    opacity: 0;
    transform: translateX(64px) scale(0.975);
    pointer-events: none;
    transition: opacity 0.42s cubic-bezier(.22,1,.36,1), transform 0.5s cubic-bezier(.22,1,.36,1), visibility 0.42s;
  }}
  .slide.active {{
    visibility: visible;
    opacity: 1;
    transform: translateX(0) scale(1);
    pointer-events: auto;
  }}

  /* Energetic entrance animations */
  @keyframes popBounce {{
    0% {{ opacity: 0; transform: translateY(-16px) scale(0.86); }}
    65% {{ opacity: 1; transform: translateY(3px) scale(1.03); }}
    100% {{ opacity: 1; transform: translateY(0) scale(1); }}
  }}
  @keyframes riseEnergetic {{
    0% {{ opacity: 0; transform: translateY(36px) scale(0.94); }}
    70% {{ opacity: 1; transform: translateY(-4px) scale(1.012); }}
    100% {{ opacity: 1; transform: translateY(0) scale(1); }}
  }}
  @keyframes floatIn {{
    0% {{ opacity: 0; transform: translateX(48px) rotate(1.5deg) scale(0.93); }}
    100% {{ opacity: 1; transform: translateX(0) rotate(0deg) scale(1); }}
  }}
  @keyframes drawDash {{
    from {{ stroke-dashoffset: 1100; }}
    to {{ stroke-dashoffset: 0; }}
  }}

  .slide.active .anim-pop {{
    animation: popBounce 0.52s cubic-bezier(.22,1,.36,1) both;
  }}
  .slide.active .anim-float-in {{
    animation: floatIn 0.72s cubic-bezier(.22,1,.36,1) 0.14s both;
  }}
  .slide.active .card,
  .slide.active .stat-box,
  .slide.active .step-card,
  .slide.active .mock-row,
  .slide.active .cover-pill,
  .slide.active .q-card,
  .slide.active .data-table tbody tr {{
    opacity: 0;
    animation: riseEnergetic 0.58s cubic-bezier(.22,1,.36,1) var(--d, 0ms) forwards;
  }}
  .slide.active .flow-line line {{
    stroke-dasharray: 1100;
    animation: drawDash 1.1s ease-out 0.1s forwards;
  }}

  @media (prefers-reduced-motion: reduce) {{
    .slide, .slide * {{
      animation: none !important;
      transition: none !important;
      opacity: 1 !important;
      transform: none !important;
    }}
  }}

  /* Header */
  .slide-header {{
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 32px;
    margin-bottom: 30px;
    position: relative;
    z-index: 2;
  }}
  .badge {{
    display: inline-flex;
    align-items: center;
    padding: 8px 18px;
    border-radius: 999px;
    background: var(--accent);
    color: #FAFAF7;
    font-size: 18px;
    font-weight: 700;
    letter-spacing: 0.08em;
    margin-bottom: 14px;
  }}
  h1 {{
    font-size: 56px;
    line-height: 1.08;
    font-weight: 800;
    color: var(--text);
    letter-spacing: -0.02em;
  }}
  .subtitle {{
    font-size: 27px;
    line-height: 1.35;
    color: var(--muted);
    margin-top: 10px;
    max-width: 1380px;
  }}
  .brand-chip {{
    flex-shrink: 0;
    height: 68px;
    border-radius: 14px;
    overflow: hidden;
    border: 2px solid var(--border);
    box-shadow: 0 8px 18px rgba(0,0,0,0.08);
    background: #2C1E68;
  }}
  .brand-chip img {{
    height: 100%;
    width: auto;
    display: block;
    object-fit: cover;
  }}

  /* Cover */
  .cover-grid {{
    display: grid;
    grid-template-columns: 1.12fr 0.88fr;
    gap: 54px;
    align-items: center;
    height: 100%;
    position: relative;
    z-index: 2;
  }}
  .cover-title {{
    font-size: 76px;
    line-height: 1.03;
    letter-spacing: -0.03em;
    margin-top: 6px;
  }}
  .cover-sub {{
    font-size: 32px;
    line-height: 1.35;
    color: var(--muted);
    margin-top: 22px;
    margin-bottom: 36px;
  }}
  .cover-pills {{
    display: flex;
    flex-direction: column;
    gap: 16px;
  }}
  .cover-pill {{
    background: var(--surface);
    border: 2px solid var(--border);
    border-left: 8px solid var(--accent-2);
    border-radius: 18px;
    padding: 18px 26px;
    box-shadow: var(--shadow);
    display: flex;
    flex-direction: column;
    gap: 4px;
  }}
  .cover-pill strong {{ font-size: 24px; color: var(--accent); }}
  .cover-pill span {{ font-size: 22px; color: var(--text); }}

  .brand-frame {{
    border-radius: 26px;
    overflow: hidden;
    border: 4px solid #fff;
    box-shadow: 0 24px 60px rgba(28, 43, 35, 0.22);
    background: #2C1E68;
  }}
  .brand-img {{
    width: 100%;
    height: auto;
    display: block;
  }}
  .cover-meta {{
    margin-top: 20px;
    display: flex;
    justify-content: center;
    gap: 14px;
    font-size: 22px;
    font-weight: 600;
    color: var(--muted);
  }}

  /* Cards & Grids */
  .grid-2 {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 28px; flex: 1; }}
  .grid-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 26px; }}
  .grid-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 24px; }}
  .compact-top {{ margin-top: 22px; flex: 0; }}
  .tall-cards {{ flex: 1; }}
  .studio-cards {{ flex: 1; align-content: stretch; }}

  .card {{
    background: var(--surface);
    border: 2px solid var(--border);
    border-left: 8px solid var(--accent);
    border-radius: var(--radius);
    padding: 28px 30px;
    box-shadow: var(--shadow);
    cursor: pointer;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 12px;
    transition: transform 0.22s cubic-bezier(.22,1,.36,1), box-shadow 0.22s ease, border-color 0.22s ease;
    position: relative;
    z-index: 2;
  }}
  .card.accent-ochre {{ border-left-color: var(--accent-2); }}
  .card:hover, .card:focus-visible {{
    transform: translateY(-6px) scale(1.015);
    box-shadow: 0 20px 42px rgba(28, 43, 35, 0.14);
    border-color: var(--accent);
    outline: none;
  }}
  .card-top {{
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 12px;
  }}
  .card h3 {{
    font-size: 31px;
    line-height: 1.18;
    font-weight: 800;
    color: var(--text);
  }}
  .card p {{
    font-size: 25px;
    line-height: 1.4;
    color: var(--muted);
  }}
  .drill-hint {{
    flex-shrink: 0;
    font-size: 16px;
    font-weight: 700;
    color: var(--accent-2);
    background: var(--accent-2-soft);
    padding: 5px 12px;
    border-radius: 999px;
    white-space: nowrap;
  }}

  /* Stats row */
  .stats-row {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 24px;
    margin-bottom: 28px;
    position: relative;
    z-index: 2;
  }}
  .stat-box {{
    background: var(--surface);
    border: 2px solid var(--border);
    border-top: 7px solid var(--accent-2);
    border-radius: var(--radius);
    padding: 22px 24px;
    text-align: center;
    box-shadow: var(--shadow);
  }}
  .stat-num {{
    font-size: 64px;
    font-weight: 900;
    color: var(--accent);
    line-height: 1.0;
    font-variant-numeric: tabular-nums;
  }}
  .stat-label {{ font-size: 24px; font-weight: 700; margin-top: 8px; color: var(--text); }}
  .stat-note {{ font-size: 19px; color: var(--muted); margin-top: 4px; }}

  /* Split + Mock UI */
  .split-2 {{
    display: grid;
    grid-template-columns: 1.15fr 0.85fr;
    gap: 34px;
    flex: 1;
    align-items: stretch;
    position: relative;
    z-index: 2;
  }}
  .stack-cards {{ display: flex; flex-direction: column; gap: 20px; justify-content: center; }}
  .mock-panel {{
    background: var(--surface);
    border: 2px solid var(--border);
    border-radius: 24px;
    padding: 32px;
    box-shadow: var(--shadow);
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 22px;
  }}
  .mock-title {{
    font-size: 28px;
    font-weight: 800;
    color: var(--accent);
  }}
  .mock-list {{ display: flex; flex-direction: column; gap: 14px; }}
  .mock-row {{
    display: grid;
    grid-template-columns: 44px 1fr auto;
    align-items: center;
    gap: 14px;
    padding: 18px 22px;
    border-radius: 16px;
    background: var(--surface-2);
    border: 2px solid transparent;
    font-size: 23px;
  }}
  .mock-row.active {{
    background: #FFFFFF;
    border-color: var(--accent);
    box-shadow: 0 6px 14px rgba(63,94,77,0.1);
  }}
  .mock-row.muted {{ opacity: 0.72; }}
  .mock-icon {{ font-size: 26px; text-align: center; color: var(--accent-2); }}
  .mock-name {{ font-weight: 700; color: var(--text); }}
  .mock-tag {{
    font-size: 18px;
    font-weight: 700;
    color: var(--accent);
    background: rgba(63,94,77,0.1);
    padding: 5px 12px;
    border-radius: 999px;
  }}
  .mock-hint {{
    font-size: 20px;
    color: var(--muted);
    background: #FFFBEB;
    border-left: 5px solid var(--accent-2);
    padding: 14px 18px;
    border-radius: 12px;
  }}

  /* Four pass flow */
  .flow-svg-wrap {{ margin: 4px 0 12px 0; position: relative; z-index: 2; }}
  .flow-line {{ width: 100%; height: 54px; display: block; }}
  .step-card {{
    background: var(--surface);
    border: 2px solid var(--border);
    border-radius: 22px;
    padding: 32px 26px;
    box-shadow: var(--shadow);
    display: flex;
    flex-direction: column;
    gap: 14px;
    cursor: pointer;
    transition: transform 0.22s ease, border-color 0.22s ease;
    position: relative;
    z-index: 2;
  }}
  .step-card:hover {{ transform: translateY(-6px); border-color: var(--accent-2); }}
  .step-num {{
    width: 62px; height: 62px;
    border-radius: 50%;
    background: var(--accent-2);
    color: #fff;
    font-size: 32px;
    font-weight: 900;
    display: flex; align-items: center; justify-content: center;
  }}
  .step-card h3 {{ font-size: 30px; font-weight: 800; color: var(--text); }}
  .step-card p {{ font-size: 24px; line-height: 1.4; color: var(--muted); flex: 1; }}
  .callout-bar {{
    margin-top: 28px;
    background: var(--surface-2);
    border-left: 8px solid var(--accent);
    padding: 20px 28px;
    border-radius: 16px;
    font-size: 24px;
    font-weight: 600;
    color: var(--text);
    position: relative;
    z-index: 2;
  }}

  .mini-legend {{
    margin-top: 26px;
    display: flex;
    justify-content: space-between;
    gap: 24px;
    background: var(--surface);
    border: 2px solid var(--border);
    border-radius: 16px;
    padding: 18px 28px;
    font-size: 22px;
    color: var(--text);
    position: relative;
    z-index: 2;
  }}
  .dot-green {{ color: var(--accent); margin-right: 6px; }}
  .dot-ochre {{ color: var(--accent-2); margin-right: 6px; }}

  /* Table */
  .table-wrap {{
    background: var(--surface);
    border: 2px solid var(--border);
    border-radius: 22px;
    overflow: hidden;
    box-shadow: var(--shadow);
    position: relative;
    z-index: 2;
  }}
  .data-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 24px;
  }}
  .data-table thead th {{
    background: var(--accent);
    color: #FAFAF7;
    text-align: left;
    padding: 20px 26px;
    font-size: 22px;
    letter-spacing: 0.03em;
  }}
  .data-table tbody td {{
    padding: 20px 26px;
    border-bottom: 1px solid var(--border);
    color: var(--text);
  }}
  .data-table tbody tr:last-child td {{ border-bottom: none; }}
  .data-table tbody tr:nth-child(even) {{ background: var(--surface-2); }}
  .tbl-pill {{
    display: inline-block;
    padding: 6px 14px;
    border-radius: 999px;
    background: rgba(63,94,77,0.12);
    color: var(--accent);
    font-weight: 700;
    font-size: 20px;
  }}

  /* Prompt box */
  .prompt-box {{
    margin-top: 28px;
    background: #1C2B23;
    color: #F3F5F0;
    border-radius: 20px;
    padding: 26px 34px;
    box-shadow: 0 14px 32px rgba(28,43,35,0.2);
    position: relative;
    z-index: 2;
  }}
  .prompt-tag {{
    display: inline-block;
    background: var(--accent-2);
    color: #fff;
    font-size: 16px;
    font-weight: 800;
    letter-spacing: 0.08em;
    padding: 5px 14px;
    border-radius: 999px;
    margin-bottom: 10px;
  }}
  .prompt-box p {{
    font-size: 26px;
    line-height: 1.42;
  }}

  /* Quiz + Close */
  .quiz-layout {{
    display: grid;
    grid-template-columns: 1.25fr 0.75fr;
    gap: 32px;
    flex: 1;
    position: relative;
    z-index: 2;
  }}
  .quiz-col {{ display: flex; flex-direction: column; gap: 16px; }}
  .q-card {{
    background: var(--surface);
    border: 2px solid var(--border);
    border-radius: 18px;
    padding: 18px 24px;
    box-shadow: var(--shadow);
  }}
  .q-text {{ font-size: 24px; font-weight: 800; margin-bottom: 12px; color: var(--text); }}
  .q-opts {{ display: flex; flex-direction: column; gap: 8px; }}
  .q-opt {{
    text-align: left;
    font-family: var(--font);
    font-size: 21px;
    padding: 10px 16px;
    border-radius: 12px;
    border: 2px solid var(--border);
    background: #fff;
    color: var(--text);
    cursor: pointer;
    transition: transform 0.14s ease, border-color 0.14s ease, background 0.14s ease;
  }}
  .q-opt:hover {{ border-color: var(--accent); transform: translateX(4px); }}
  .q-opt.correct {{ background: #DCFCE7; border-color: #15803D; color: #14532D; font-weight: 700; }}
  .q-opt.wrong {{ background: #FEE2E2; border-color: #B91C1C; color: #7F1D1D; }}
  .q-feedback {{
    margin-top: 8px;
    font-size: 19px;
    font-weight: 600;
    color: var(--accent);
    min-height: 24px;
  }}

  .close-col {{ display: flex; flex-direction: column; }}
  .close-brand-card {{
    background: var(--surface);
    border: 2px solid var(--border);
    border-radius: 24px;
    padding: 26px;
    box-shadow: var(--shadow);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 20px;
    height: 100%;
  }}
  .close-logo-img {{
    width: 100%;
    height: auto;
    border-radius: 16px;
    display: block;
  }}
  .close-msg {{
    text-align: center;
  }}
  .close-msg h3 {{ font-size: 32px; font-weight: 800; color: var(--accent); }}
  .close-msg p {{ font-size: 23px; color: var(--muted); margin-top: 8px; line-height: 1.35; }}
  .social-img {{
    width: 100%;
    height: auto;
    border-radius: 16px;
    border: 2px solid var(--border);
    background: #F4F4F4;
    display: block;
  }}

  /* Subtitles */
  .subtitles-bar {{
    position: absolute;
    bottom: 92px;
    left: 50%;
    transform: translateX(-50%);
    max-width: 1520px;
    width: max-content;
    background: rgba(20, 30, 24, 0.88);
    color: #F8FAF7;
    padding: 14px 28px;
    border-radius: 14px;
    font-size: 26px;
    line-height: 1.35;
    text-align: center;
    z-index: 30;
    display: none;
    box-shadow: 0 10px 26px rgba(0,0,0,0.28);
  }}
  .subtitles-bar.show {{ display: block; }}

  /* Progress bar on top of dock */
  .audio-progress {{
    position: absolute;
    bottom: 74px;
    left: 0;
    width: 100%;
    height: 6px;
    background: rgba(63, 94, 77, 0.2);
    z-index: 41;
  }}
  .audio-progress-fill {{
    height: 100%;
    width: 0%;
    background: linear-gradient(90deg, var(--accent), var(--accent-2));
    transition: width 0.12s linear;
  }}

  /* Bottom Control Dock */
  .dock {{
    position: absolute;
    bottom: 0;
    left: 0;
    right: 0;
    height: 74px;
    background: #1C2B23;
    color: #F3F5F0;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 32px;
    z-index: 40;
    font-size: 20px;
  }}
  .dock-group {{ display: flex; align-items: center; gap: 12px; }}
  .dock button, .dock select {{
    background: rgba(255,255,255,0.12);
    color: #F3F5F0;
    border: 1px solid rgba(255,255,255,0.2);
    border-radius: 10px;
    padding: 9px 16px;
    font-family: var(--font);
    font-size: 18px;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.15s ease;
  }}
  .dock button:hover, .dock select:hover {{ background: rgba(255,255,255,0.24); }}
  .dock button.on {{ background: var(--accent-2); border-color: var(--accent-2); color: #fff; }}
  .dock select option {{ color: #1C2B23; background: #fff; }}
  .slide-counter {{ font-weight: 800; font-variant-numeric: tabular-nums; min-width: 82px; text-align: center; }}

  /* Overlays: Drilldown, Script, Index */
  .modal-backdrop {{
    position: absolute;
    inset: 0;
    background: rgba(20, 30, 24, 0.55);
    display: none;
    align-items: center;
    justify-content: center;
    z-index: 60;
  }}
  .modal-backdrop.open {{ display: flex; }}
  .modal-card {{
    background: var(--surface);
    color: var(--text);
    width: 860px;
    max-width: 90%;
    border-radius: 26px;
    padding: 40px 44px;
    box-shadow: 0 28px 80px rgba(0,0,0,0.35);
    border-top: 8px solid var(--accent-2);
    animation: popBounce 0.3s ease-out both;
  }}
  .modal-card h2 {{ font-size: 38px; margin-bottom: 16px; color: var(--accent); }}
  .modal-card p {{ font-size: 27px; line-height: 1.5; color: var(--text); }}
  .modal-close {{
    margin-top: 26px;
    background: var(--accent);
    color: #fff;
    border: none;
    padding: 12px 26px;
    border-radius: 12px;
    font-size: 21px;
    font-weight: 700;
    cursor: pointer;
  }}

  .drawer {{
    position: absolute;
    top: 28px;
    right: 28px;
    bottom: 96px;
    width: 520px;
    background: var(--surface);
    border: 2px solid var(--border);
    border-radius: 22px;
    box-shadow: 0 20px 60px rgba(0,0,0,0.3);
    padding: 28px 30px;
    display: none;
    flex-direction: column;
    z-index: 55;
  }}
  .drawer.open {{ display: flex; }}
  .drawer-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 18px;
    padding-bottom: 12px;
    border-bottom: 2px solid var(--border);
  }}
  .drawer-head h2 {{ font-size: 28px; color: var(--accent); }}
  .drawer-head button {{
    background: var(--surface-2);
    border: none;
    border-radius: 10px;
    padding: 6px 14px;
    font-size: 20px;
    cursor: pointer;
    font-weight: 700;
  }}
  .drawer-body {{
    font-size: 24px;
    line-height: 1.55;
    overflow-y: auto;
    color: var(--text);
  }}
  .idx-list {{ display: flex; flex-direction: column; gap: 10px; overflow-y: auto; }}
  .idx-item {{
    display: flex;
    align-items: center;
    gap: 14px;
    text-align: left;
    padding: 12px 16px;
    border-radius: 12px;
    border: 2px solid var(--border);
    background: #fff;
    cursor: pointer;
    font-family: var(--font);
    font-size: 21px;
    color: var(--text);
  }}
  .idx-item strong {{ color: var(--accent-2); font-variant-numeric: tabular-nums; }}
  .idx-item.current {{ background: var(--surface-2); border-color: var(--accent); font-weight: 700; }}

  /* Print to PDF */
  @media print {{
    html, body {{ overflow: visible; background: #fff; height: auto; }}
    .viewport {{ display: block; height: auto; width: auto; }}
    .stage {{ transform: none !important; width: 100%; height: auto; box-shadow: none; }}
    .slide {{
      position: relative !important;
      visibility: visible !important;
      opacity: 1 !important;
      transform: none !important;
      page-break-after: always;
      width: 1920px;
      height: 1080px;
      pointer-events: auto;
    }}
    .dock, .audio-progress, .subtitles-bar, .drawer, .modal-backdrop {{ display: none !important; }}
  }}
</style>
</head>
<body>
<div class="viewport">
  <div class="stage" id="stage">
{chr(10).join(sections_html)}

    <div class="subtitles-bar" id="subtitles"></div>

    <div class="audio-progress" aria-hidden="true">
      <div class="audio-progress-fill" id="progressFill"></div>
    </div>

    <div class="dock" role="toolbar" aria-label="Controles de presentación">
      <div class="dock-group">
        <button id="btnPrev" title="Anterior (←)">←</button>
        <span class="slide-counter" id="counter">1 / {len(SLIDES)}</span>
        <button id="btnNext" title="Siguiente (→)">→</button>
        <button id="btnPlay" title="Reproducir / Pausar (P)">▶ Reproducir</button>
        <select id="speedSel" title="Velocidad de narración">
          <option value="0.9">0.9x</option>
          <option value="1" selected>1.0x</option>
          <option value="1.15">1.15x</option>
          <option value="1.25">1.25x</option>
        </select>
        <button id="btnAuto" class="on" title="Auto-avance">Auto: ON</button>
      </div>
      <div class="dock-group">
        <button id="btnSubs" title="Subtítulos (S)">Subtítulos (S)</button>
        <button id="btnScript" title="Guión (G)">Guión (G)</button>
        <button id="btnIndex" title="Índice (M)">Índice (M)</button>
      </div>
    </div>

    <!-- Drilldown modal -->
    <div class="modal-backdrop" id="drillModal" role="dialog" aria-modal="true">
      <div class="modal-card">
        <h2 id="drillTitle"></h2>
        <p id="drillDetail"></p>
        <button class="modal-close" id="drillClose">Cerrar</button>
      </div>
    </div>

    <!-- Script drawer -->
    <aside class="drawer" id="scriptDrawer" aria-label="Guión de la diapositiva">
      <div class="drawer-head">
        <h2>Guión · Diapositiva <span id="scriptNum">1</span></h2>
        <button id="scriptClose">✕</button>
      </div>
      <div class="drawer-body" id="scriptText"></div>
    </aside>

    <!-- Index drawer -->
    <aside class="drawer" id="indexDrawer" aria-label="Índice rápido">
      <div class="drawer-head">
        <h2>Índice rápido</h2>
        <button id="indexClose">✕</button>
      </div>
      <div class="idx-list" id="idxList">
{chr(10).join(index_items)}
      </div>
    </aside>
  </div>
</div>

<audio id="player" preload="auto"></audio>

<script>
(() => {{
  const NARRATIONS = {narrations_json};
  const TITLES = {titles_json};
  const AUDIO_TRACKS = {audio_json};

  const slides = Array.from(document.querySelectorAll('.slide'));
  const total = slides.length;
  const stage = document.getElementById('stage');
  const player = document.getElementById('player');
  const counter = document.getElementById('counter');
  const btnPrev = document.getElementById('btnPrev');
  const btnNext = document.getElementById('btnNext');
  const btnPlay = document.getElementById('btnPlay');
  const btnAuto = document.getElementById('btnAuto');
  const btnSubs = document.getElementById('btnSubs');
  const btnScript = document.getElementById('btnScript');
  const btnIndex = document.getElementById('btnIndex');
  const speedSel = document.getElementById('speedSel');
  const subtitles = document.getElementById('subtitles');
  const progressFill = document.getElementById('progressFill');
  const scriptDrawer = document.getElementById('scriptDrawer');
  const scriptNum = document.getElementById('scriptNum');
  const scriptText = document.getElementById('scriptText');
  const indexDrawer = document.getElementById('indexDrawer');
  const idxItems = Array.from(document.querySelectorAll('.idx-item'));
  const drillModal = document.getElementById('drillModal');
  const drillTitle = document.getElementById('drillTitle');
  const drillDetail = document.getElementById('drillDetail');

  let current = 0;
  let autoAdvance = true;
  let showSubs = false;
  let isPlaying = false;

  function fitStage() {{
    const s = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
    stage.style.transform = 'scale(' + s + ')';
  }}
  window.addEventListener('resize', fitStage);
  fitStage();

  function splitSentences(text) {{
    return text.split(/(?<=[.,;:])\\s+/).filter(Boolean);
  }}

  function updateSubtitle() {{
    if (!showSubs) return;
    const parts = splitSentences(NARRATIONS[current]);
    if (!parts.length) return;
    const dur = player.duration || 1;
    const ratio = Math.min(0.999, Math.max(0, (player.currentTime || 0) / dur));
    const idx = Math.floor(ratio * parts.length);
    subtitles.textContent = parts[idx] || parts[0];
  }}

  function goTo(idx, autoPlay) {{
    const next = Math.max(0, Math.min(total - 1, idx));
    slides[current].classList.remove('active');
    current = next;
    slides[current].classList.add('active');
    counter.textContent = (current + 1) + ' / ' + total;
    scriptNum.textContent = String(current + 1);
    scriptText.textContent = NARRATIONS[current];
    idxItems.forEach((el, i) => el.classList.toggle('current', i === current));
    progressFill.style.width = '0%';
    player.src = AUDIO_TRACKS[current];
    player.playbackRate = parseFloat(speedSel.value);
    if (showSubs) {{
      subtitles.textContent = splitSentences(NARRATIONS[current])[0] || '';
    }}
    if (autoPlay) {{
      player.play().then(() => {{
        isPlaying = true;
        btnPlay.textContent = '⏸ Pausar';
        btnPlay.classList.add('on');
      }}).catch(() => {{
        isPlaying = false;
        btnPlay.textContent = '▶ Reproducir';
        btnPlay.classList.remove('on');
      }});
    }} else {{
      player.pause();
      isPlaying = false;
      btnPlay.textContent = '▶ Reproducir';
      btnPlay.classList.remove('on');
    }}
  }}

  function togglePlay() {{
    if (player.paused) {{
      if (!player.src) player.src = AUDIO_TRACKS[current];
      player.playbackRate = parseFloat(speedSel.value);
      player.play().then(() => {{
        isPlaying = true;
        btnPlay.textContent = '⏸ Pausar';
        btnPlay.classList.add('on');
      }}).catch(() => {{}});
    }} else {{
      player.pause();
      isPlaying = false;
      btnPlay.textContent = '▶ Reproducir';
      btnPlay.classList.remove('on');
    }}
  }}

  player.addEventListener('timeupdate', () => {{
    if (player.duration) {{
      progressFill.style.width = ((player.currentTime / player.duration) * 100).toFixed(1) + '%';
    }}
    updateSubtitle();
  }});

  player.addEventListener('ended', () => {{
    progressFill.style.width = '100%';
    if (autoAdvance && current < total - 1) {{
      setTimeout(() => goTo(current + 1, true), 450);
    }} else {{
      isPlaying = false;
      btnPlay.textContent = '▶ Reproducir';
      btnPlay.classList.remove('on');
    }}
  }});

  btnPrev.addEventListener('click', () => goTo(current - 1, isPlaying));
  btnNext.addEventListener('click', () => goTo(current + 1, isPlaying));
  btnPlay.addEventListener('click', togglePlay);
  speedSel.addEventListener('change', () => {{
    player.playbackRate = parseFloat(speedSel.value);
  }});
  btnAuto.addEventListener('click', () => {{
    autoAdvance = !autoAdvance;
    btnAuto.textContent = autoAdvance ? 'Auto: ON' : 'Auto: OFF';
    btnAuto.classList.toggle('on', autoAdvance);
  }});
  btnSubs.addEventListener('click', () => {{
    showSubs = !showSubs;
    subtitles.classList.toggle('show', showSubs);
    btnSubs.classList.toggle('on', showSubs);
    updateSubtitle();
  }});
  btnScript.addEventListener('click', () => {{
    indexDrawer.classList.remove('open');
    scriptDrawer.classList.toggle('open');
  }});
  document.getElementById('scriptClose').addEventListener('click', () => scriptDrawer.classList.remove('open'));
  btnIndex.addEventListener('click', () => {{
    scriptDrawer.classList.remove('open');
    indexDrawer.classList.toggle('open');
  }});
  document.getElementById('indexClose').addEventListener('click', () => indexDrawer.classList.remove('open'));
  idxItems.forEach((el) => {{
    el.addEventListener('click', () => {{
      const target = parseInt(el.dataset.go, 10);
      indexDrawer.classList.remove('open');
      goTo(target, isPlaying);
    }});
  }});

  // Drilldown cards
  document.querySelectorAll('[data-detail]').forEach((card) => {{
    const openDrill = () => {{
      drillTitle.textContent = card.dataset.title || '';
      drillDetail.textContent = card.dataset.detail || '';
      drillModal.classList.add('open');
    }};
    card.addEventListener('click', openDrill);
    card.addEventListener('keydown', (e) => {{
      if (e.key === 'Enter' || e.key === ' ') {{
        e.preventDefault();
        openDrill();
      }}
    }});
  }});
  document.getElementById('drillClose').addEventListener('click', () => drillModal.classList.remove('open'));
  drillModal.addEventListener('click', (e) => {{
    if (e.target === drillModal) drillModal.classList.remove('open');
  }});

  // Micro-quiz
  document.querySelectorAll('.q-opt').forEach((btn) => {{
    btn.addEventListener('click', () => {{
      const card = btn.closest('.q-card');
      const correctIdx = parseInt(card.dataset.correct, 10);
      const chosenIdx = parseInt(btn.dataset.oi, 10);
      const opts = card.querySelectorAll('.q-opt');
      opts.forEach((o, i) => {{
        o.classList.remove('correct', 'wrong');
        if (i === correctIdx) o.classList.add('correct');
        else if (i === chosenIdx) o.classList.add('wrong');
      }});
      const fb = card.querySelector('.q-feedback');
      fb.textContent = (chosenIdx === correctIdx ? '✓ ' : '✗ ') + card.dataset.feedback;
      fb.style.color = chosenIdx === correctIdx ? '#15803D' : '#B91C1C';
    }});
  }});

  // Keyboard shortcuts
  window.addEventListener('keydown', (e) => {{
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA' || e.target.tagName === 'SELECT') return;
    if (e.key === 'ArrowRight') goTo(current + 1, isPlaying);
    else if (e.key === 'ArrowLeft') goTo(current - 1, isPlaying);
    else if (e.key === ' ') {{ e.preventDefault(); goTo(current + 1, isPlaying); }}
    else if (e.key.toLowerCase() === 'p') togglePlay();
    else if (e.key.toLowerCase() === 's') btnSubs.click();
    else if (e.key.toLowerCase() === 'g') btnScript.click();
    else if (e.key.toLowerCase() === 'm') btnIndex.click();
    else if (e.key === 'Escape') {{
      drillModal.classList.remove('open');
      scriptDrawer.classList.remove('open');
      indexDrawer.classList.remove('open');
    }}
  }});

  goTo(0, false);
}})();
</script>
</body>
</html>
"""


async def main():
    print("Optimizando logos institucionales EDUC·AI...")
    logo_uri = image_to_data_uri(LOGO_BANNER_SRC, max_dim=1200, quality=84)
    social_uri = image_to_data_uri(SOCIAL_BANNER_SRC, max_dim=1000, quality=84)
    print("Sintetizando audios con edge-tts (es-AR-ElenaNeural)...")
    audio_map = await synth_all()
    html = build_html(audio_map, logo_uri, social_uri)
    OUT_HTML.write_text(html, encoding="utf-8")
    mb = OUT_HTML.stat().st_size / (1024 * 1024)
    print(f"Generado: {OUT_HTML} ({mb:.2f} MB)")


if __name__ == "__main__":
    asyncio.run(main())
