import asyncio
import base64
import io
import json
from pathlib import Path

import edge_tts
from PIL import Image

VOICE = "es-AR-ElenaNeural"
OUT_HTML = Path("presentacion-curaduria-didactica-ai-narrada.html")
CACHE_DIR = Path("build/audio_cache/curaduria_didactica_ai")
CACHE_DIR.mkdir(parents=True, exist_ok=True)

LOGO_BANNER_SRC = Path(
    r"C:\Users\mfischer\.gemini\antigravity\brain\c42fc5a6-3970-46dc-a535-0359d383ec00\.user_uploaded\media_1798477590556_9809809f.jpg"
)
SOCIAL_BANNER_SRC = Path(
    r"C:\Users\mfischer\.gemini\antigravity\brain\c42fc5a6-3970-46dc-a535-0359d383ec00\.user_uploaded\media_1798477584030_38665d56.jpg"
)


def image_to_data_uri(path: Path, max_dim: int = 1100, quality: int = 82) -> str:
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
        "menu_title": "Portada: Curaduría Didáctica con IA",
        "part": "INICIO",
        "narration": (
            "Hola colegas, bienvenidos. Hoy vamos a ver cómo usar Google NotebookLM "
            "para ordenar apuntes, preparar clases y crear materiales listos para la escuela secundaria, "
            "sin perder tiempo ni lidiar con respuestas inventadas. Lo recorremos en tres partes muy concretas: "
            "organización de fuentes, prompting para adaptar contenidos y generación de recursos desde el panel Studio."
        ),
    },
    {
        "id": 2,
        "menu_title": "Contexto cerrado y citas verificables",
        "part": "PARTE 1 · ORGANIZACIÓN",
        "narration": (
            "La gran diferencia frente a un chatbot abierto es que NotebookLM trabaja en contexto cerrado. "
            "Lee únicamente las fuentes que vos cargás en cada cuaderno, sin buscar en internet ni mezclar temas de otros cursos. "
            "Por eso inventa mucho menos y siempre te devuelve citas exactas del texto de origen. "
            "Además, si vinculás archivos de Google Drive, se actualizan solos cuando modificás el original."
        ),
    },
    {
        "id": 3,
        "menu_title": "Límites y curaduría inicial",
        "part": "PARTE 1 · ORGANIZACIÓN",
        "narration": (
            "Para arrancar sin abrumarte, entrás a notebooklm punto google y creás un cuaderno por materia o unidad, "
            "poniéndole un nombre claro desde el primer minuto. En el plan gratuito podés tener hasta cien cuadernos y cincuenta fuentes por cuaderno. "
            "Pero el secreto no es llenar todo de golpe: conviene empezar con cinco a diez documentos clave, "
            "priorizar fuentes primarias y evitar duplicados que distorsionen las respuestas."
        ),
    },
    {
        "id": 4,
        "menu_title": "Source Pinning y orden a escala",
        "part": "PARTE 1 · ORGANIZACIÓN",
        "narration": (
            "Cuando tu cuaderno crece, necesitás controlar qué lee la inteligencia artificial en cada tarea. "
            "Para eso sirve el fijado selectivo de fuentes: con unas casillas elegís si la respuesta sale de una sola guía o de toda la unidad. "
            "Y como no hay carpetas anidadas, organizamos a escala con Colecciones, el destacado con estrella "
            "y prefijos simples en los títulos, como CURSO o DONE para archivar lo que ya diste."
        ),
    },
    {
        "id": 5,
        "menu_title": "Análisis en cuatro pasadas (Multi-Pass)",
        "part": "PARTE 1 · ORGANIZACIÓN",
        "narration": (
            "Antes de pedir un resumen final, te conviene auditar tus materiales en cuatro pasadas cortas. "
            "Primero mirás la Guía del cuaderno para ver los ejes centrales. "
            "Segundo fijás las fuentes clave y hacés preguntas puntuales. "
            "Tercero sintetizás y cruzás posturas entre autores. "
            "Y cuarto preguntás qué temas importantes faltan: esa detección de vacíos te dice exactamente qué lectura te conviene sumar."
        ),
    },
    {
        "id": 6,
        "menu_title": "Videos de YouTube y audios a texto",
        "part": "PARTE 2 · PROMPTING",
        "narration": (
            "Si trabajás con clases grabadas o videos educativos, NotebookLM te ahorra horas de escucha. "
            "Con cualquier link público de YouTube que tenga subtítulos, extrae la transcripción completa con marcas de tiempo para citar el minuto exacto. "
            "Y también acepta audios en MP3, WAV o M4A de hasta doscientos megabytes. "
            "Eso sí: recordá que no interpreta gráficos sin narración ni procesa videos privados."
        ),
    },
    {
        "id": 7,
        "menu_title": "Semáforo de formatos y puntos de falla",
        "part": "PARTE 2 · PROMPTING",
        "narration": (
            "No todos los archivos se leen con la misma calidad. Los documentos de Google Workspace se llevan el verde porque se extraen limpio y se sincronizan solos. "
            "Los PDFs de texto, Word y PowerPoint funcionan muy bien, aunque en escaneos o gráficos complejos se pierde detalle visual. "
            "Las imágenes y tablas CSV hoy se leen con OCR. Y en páginas web con muro de pago o mucho JavaScript, conviene guardarlas como PDF o pegar el texto."
        ),
    },
    {
        "id": 8,
        "menu_title": "Chat de 10.000 caracteres y Notas Plantilla",
        "part": "PARTE 2 · PROMPTING",
        "narration": (
            "Ahora el chat admite hasta diez mil caracteres por mensaje y guarda el historial entre sesiones, "
            "así que podés pedir adaptaciones precisas para tu grupo de secundaria en vez de conformarte con respuestas genéricas. "
            "Un truco muy práctico es crear una Nota Plantilla con la estructura que siempre usás en clase, "
            "por ejemplo idea central, evidencia, dudas frecuentes y actividad. Cuando actualizás Drive, regenerás todo en minutos."
        ),
    },
    {
        "id": 9,
        "menu_title": "Panel Studio: recursos listos para clase",
        "part": "PARTE 3 · PANEL STUDIO",
        "narration": (
            "En el panel Studio convertís tus fuentes en materiales listos para compartir con tus estudiantes. "
            "Podés generar guías de estudio, glosarios, flashcards exportables a CSV y listados de preguntas frecuentes. "
            "También mapas mentales, líneas de tiempo, infografías, cuestionarios rápidos, presentaciones y tablas para Google Sheets. "
            "Y para quienes prefieren escuchar o mirar, crea resúmenes en formato podcast de audio y video."
        ),
    },
    {
        "id": 10,
        "menu_title": "Micro-quiz de repaso y cierre",
        "part": "CIERRE INTERACTIVO",
        "narration": (
            "Para cerrar, te dejamos cuatro preguntas rápidas para fijar lo más importante antes de probarlo en tu próxima unidad. "
            "Elegí una opción en cada tarjeta y vas a ver la devolución al instante. "
            "Si querés, hacé clic en las fichas de las diapositivas anteriores para repasar cualquier truco o límite de exportación. "
            "Muchas gracias por sumarte y éxitos armando tus cuadernos."
        ),
    },
]

DRILLDOWNS = {
    "rag": {
        "tag": "ARQUITECTURA RAG",
        "title": "¿Por qué reduce alucinaciones?",
        "body": "La generación aumentada por recuperación (RAG) obliga al modelo a buscar primero en tus fuentes cargadas y redactar únicamente a partir de esos pasajes. No navega internet ni mezcla información entre cuadernos.",
        "tip": "Ideal para evaluar o estudiar con bibliografía específica del diseño curricular.",
    },
    "citas": {
        "tag": "TRAZABILIDAD",
        "title": "Citas verificables en un clic",
        "body": "Cada afirmación incluye un número de cita que salta directo al párrafo original del documento, diapositiva o marca de tiempo de YouTube.",
        "tip": "Enseñale a tus estudiantes a verificar siempre el número de cita antes de copiar una definición.",
    },
    "drive": {
        "tag": "GOOGLE WORKSPACE",
        "title": "Sincronización en vivo desde Drive",
        "body": "Los Google Docs, Slides y Sheets vinculados se actualizan automáticamente cuando editás el original. Atención: si revocás el permiso en Drive, el archivo deja de leerse pero sigue ocupando cupo en el cuaderno.",
        "tip": "Si dejás de usar un archivo sin permiso, borralo manualmente de la lista de fuentes.",
    },
    "gradual": {
        "tag": "CURADURÍA PREVIA",
        "title": "Regla de carga gradual",
        "body": "Subir 50 documentos de una sola vez diluye el foco de las respuestas. Empezá con 5 a 10 materiales esenciales (programa, clase base y 3–5 lecturas) y sumá más recién cuando detectes vacíos.",
        "tip": "10 fuentes bien elegidas y estructuradas superan a 40 superpuestas.",
    },
    "primarias": {
        "tag": "CALIDAD DEL INSUMO",
        "title": "Fuentes primarias y sin duplicados",
        "body": "Los textos originales o apuntes propios rinden mucho mejor que resúmenes de terceros. Cargar dos copias del mismo tema sesga el peso que la IA le da a esa idea repetida.",
        "tip": "Usá encabezados claros (títulos y subtítulos) en tus Docs para síntesis más precisas.",
    },
    "pinning": {
        "tag": "SOURCE PINNING",
        "title": "Fijado selectivo con casillas",
        "body": "Cada fuente tiene una casilla de verificación. Desactivá las que no necesites para acotar una consigna a una única lectura, clase o autor sin borrar nada del cuaderno.",
        "tip": "Perfecto para comparar dos textos distintos en dos consultas seguidas.",
    },
    "escala": {
        "tag": "ORGANIZACIÓN A ESCALA",
        "title": "Colecciones, estrella y prefijos",
        "body": "NotebookLM no tiene carpetas anidadas nativas. Para ordenar todo el año escolar, combiná Colecciones, el destacado con estrella y prefijos fijos: por ejemplo 'CURSO: 3°B', fecha o 'DONE —' para archivar.",
        "tip": "Mantené un único cuaderno por unidad o proyecto para no cruzar vocabularios.",
    },
    "pass1": {
        "tag": "PASADA 1 · ORIENTACIÓN",
        "title": "Guía del cuaderno (Notebook Guide)",
        "body": "Al cargar las fuentes, NotebookLM genera una vista panorámica con los temas centrales, preguntas sugeridas y accesos directos a artefactos en un clic.",
        "tip": "Usala para armar el mapa inicial de tu secuencia didáctica.",
    },
    "pass2": {
        "tag": "PASADA 2 · PROFUNDIZACIÓN",
        "title": "Consultas focalizadas con pinning",
        "body": "Activá solo las fuentes de un subtema y hacé preguntas concretas: ejemplos cotidianos para adolescentes, definiciones con citas o contrastes de conceptos.",
        "tip": "Pedí siempre que indique si un dato no aparece en el material.",
    },
    "pass3": {
        "tag": "PASADA 3 · SÍNTESIS",
        "title": "Cruce entre autores y cuadernos de comparación",
        "body": "Agrupá bibliografías o posturas contrapuestas en un mismo cuaderno para pedir una tabla de acuerdos, desacuerdos y solidez de la evidencia de cada una.",
        "tip": "Excelente disparador para debates guiados en nivel medio.",
    },
    "pass4": {
        "tag": "PASADA 4 · DETECCIÓN DE VACÍOS",
        "title": "¿Qué falta cubrir en tus fuentes?",
        "body": "Preguntá explícitamente qué conceptos clave del programa no están presentes o quedaron superficiales en los archivos actuales. Así sabés qué lectura o video incorporar.",
        "tip": "Evita descubrir un hueco conceptual el día anterior al examen.",
    },
    "yt": {
        "tag": "YOUTUBE",
        "title": "Transcripción con marcas de tiempo",
        "body": "Pegás la URL pública de un video con subtítulos (automáticos o humanos). Extrae texto buscable, título, canal, descripción y citas con el minuto exacto.",
        "tip": "Limitación: no lee gráficos ni diapositivas si el orador no los menciona, ni acepta videos privados o sin subtítulos.",
    },
    "audio": {
        "tag": "ARCHIVOS DE AUDIO",
        "title": "MP3, WAV y M4A hasta 200 MB",
        "body": "Subí grabaciones de clases, entrevistas o explicaciones propias. La plataforma transcribe todo automáticamente para que busques conceptos clave sin reescuchar la grabación entera.",
        "tip": "Combiná el audio de tu clase con el PDF de la guía para generar un resumen integrado.",
    },
    "fmt_gw": {
        "tag": "CALIDAD EXCELENTE",
        "title": "Google Workspace (Docs, Slides, Sheets)",
        "body": "Soporta hasta 500.000 palabras en Docs, 100 diapositivas en Slides y 100.000 tokens en Sheets, con sincronización automática desde Drive.",
        "tip": "Formato recomendado para tus planificaciones y apuntes vivos de cátedra.",
    },
    "fmt_doc": {
        "tag": "CALIDAD BUENA (CON CUIDADO EN GRÁFICOS)",
        "title": "PDF, DOCX, PPTX, TXT, Markdown y ePub",
        "body": "Hasta 500.000 palabras o 200 MB por archivo si el PDF tiene texto seleccionable. En escaneos tipo imagen o diagramas complejos, solo lee etiquetas de texto y pierde la lectura visual.",
        "tip": "Si un PDF está escaneado, pasalo antes por OCR o revisá las tablas manualmente.",
    },
    "fmt_ocr": {
        "tag": "INCORPORACIÓN RECIENTE",
        "title": "Imágenes (JPG, PNG, GIF) y CSV",
        "body": "Reconocimiento óptico de caracteres (OCR) para fotos de pizarrones o fichas, y lectura directa de datos estructurados en formato CSV.",
        "tip": "Asegurate de que las fotos tengan buena luz y foco para minimizar errores de lectura.",
    },
    "fmt_web": {
        "tag": "PUNTOS DE FALLA EN WEB",
        "title": "Páginas web (URLs públicas)",
        "body": "Solo importa el texto público visible (omite widgets e imágenes). Falla o queda en blanco ante muros de pago (paywalls), contraseñas o sitios con JavaScript pesado.",
        "tip": "Solución rápida: guardá la página como PDF o copiá y pegá el texto limpio como nota.",
    },
    "plantilla": {
        "tag": "ESTANDARIZACIÓN",
        "title": "Notas Plantilla (Template Notes)",
        "body": "Creá una nota con el esquema que siempre repetís (ej. Idea central · Evidencia citada · Error frecuente · Actividad práctica) y fijala como fuente de referencia en cada pedido.",
        "tip": "Garantiza salidas homogéneas para todas las unidades del curso.",
    },
    "moodle": {
        "tag": "PUENTE A MOODLE",
        "title": "Integración con el aula virtual",
        "body": "Las salidas textuales depuradas en NotebookLM (glosarios, preguntas, guías) pueden adaptarse luego a formatos de importación de Moodle como bancos GIFT/XML o recursos Libro y SCORM.",
        "tip": "Revisá siempre las respuestas antes de publicarlas en tu aula.",
    },
    "st_guias": {
        "tag": "ESTUDIO Y VOCABULARIO",
        "title": "Guías, Glosarios y Flashcards CSV",
        "body": "Consolida transcripciones, notas y PDFs en una Guía de estudio. Las Flashcards se generan en pares pregunta-respuesta y pueden exportarse directamente a CSV.",
        "tip": "Las flashcards en CSV son fáciles de importar a otras apps o planillas.",
    },
    "st_docs": {
        "tag": "SÍNTESIS EJECUTIVA",
        "title": "Briefing Docs, FAQ y Tablas de contenido",
        "body": "Resume múltiples fuentes en documentos ejecutivos, listados estructurados de Preguntas Frecuentes (FAQ) e índices temáticos para orientar al grupo.",
        "tip": "Ideal como lectura corta previa a una evaluación o trabajo práctico.",
    },
    "st_vis": {
        "tag": "VISUALIZACIÓN",
        "title": "Mapas mentales, Líneas de tiempo e Infografías",
        "body": "Los mapas mentales muestran relaciones entre conceptos, las líneas de tiempo ordenan procesos e historia, y las infografías permiten ajustar idioma, orientación y nivel de detalle.",
        "tip": "Sumá una instrucción breve en el prompt para orientar la infografía a nivel secundario.",
    },
    "st_eval": {
        "tag": "EVALUACIÓN, SLIDES Y MULTIMEDIA",
        "title": "Quiz, Slide Decks, Tablas, Audio y Video",
        "body": "Genera cuestionarios (elegís cantidad, dificultad y tema), diapositivas exportables a PPTX/PDF, tablas exportables a Google Sheets, y resúmenes tipo podcast (Audio y Video Overviews).",
        "tip": "Límite actual: no hay exportación masiva automática ni exportación nativa directa de cuestionarios o historiales completos de chat.",
    },
}

QUIZ_QUESTIONS = [
    {
        "q": "1. ¿Por qué NotebookLM reduce el riesgo de información inventada frente a un chatbot abierto?",
        "options": [
            "Porque busca siempre en las primeras páginas de Google.",
            "Porque opera en contexto cerrado (RAG) usando solo tus fuentes cargadas y con citas verificables.",
            "Porque no permite cargar archivos PDF ni enlaces.",
        ],
        "correct": 1,
        "why": "Exacto: el contexto cerrado (RAG) limita las respuestas a las fuentes de tu cuaderno e incluye citas al pasaje exacto.",
    },
    {
        "q": "2. ¿Cuál es la recomendación para empezar un cuaderno nuevo con buen foco?",
        "options": [
            "Subir 50 documentos de una sola vez, incluyendo resúmenes repetidos.",
            "Arrancar con 5 a 10 fuentes primarias bien estructuradas y sumar otras al detectar vacíos.",
            "Cargar únicamente enlaces a páginas con muro de pago.",
        ],
        "correct": 1,
        "why": "¡Muy bien! Empezar con 5–10 fuentes primarias evita diluir el foco y evita sesgos por documentos duplicados.",
    },
    {
        "q": "3. Si una página web falla o se importa en blanco en NotebookLM, ¿qué conviene hacer?",
        "options": [
            "Reintentar diez veces seguidas con el mismo link.",
            "Guardarla como PDF o copiar y pegar el texto directamente.",
            "Convertirla en un archivo de audio WAV.",
        ],
        "correct": 1,
        "why": "Correcto: los paywalls o sitios con mucho JavaScript bloquean la lectura automática; PDF o texto pegado lo resuelve.",
    },
    {
        "q": "4. ¿Cuál de estos recursos de Studio tiene exportación directa a formato CSV?",
        "options": [
            "Flashcards.",
            "El historial completo del chat.",
            "Los cuestionarios (Quiz) con exportación masiva automática.",
        ],
        "correct": 0,
        "why": "¡Excelente! Las Flashcards se exportan directo a CSV, las tablas a Google Sheets y los reportes a Google Docs.",
    },
]


async def synthesize_all() -> dict[int, str]:
    audio_map: dict[int, str] = {}
    for s in SLIDES:
        sid = s["id"]
        mp3_path = CACHE_DIR / f"slide-{sid:02d}.mp3"
        if not mp3_path.exists():
            print(f"  Sintetizando slide {sid:02d} ({VOICE})...")
            comm = edge_tts.Communicate(s["narration"], VOICE, rate="+0%")
            await comm.save(str(mp3_path))
        else:
            print(f"  Caché reutilizado slide {sid:02d}")
        b64 = base64.b64encode(mp3_path.read_bytes()).decode("ascii")
        audio_map[sid] = f"data:audio/mpeg;base64,{b64}"
    return audio_map


def header_bar(part: str, slide_num: int, total: int, logo_uri: str) -> str:
    return f"""
    <header class="slide-header">
      <div class="part-pill">{part}</div>
      <div class="header-right">
        <img src="{logo_uri}" alt="EDUC·AI" class="hdr-logo" />
        <span class="slide-counter">{slide_num:02d} / {total:02d}</span>
      </div>
    </header>"""


def build_slides_html(logo_uri: str, social_uri: str) -> str:
    total = len(SLIDES)
    sections = []

    # Slide 1: Portada
    sections.append(f"""
  <section class="slide active s-cover" data-slide="1">
    <div class="cover-grid">
      <div class="cover-left">
        <div class="brand-badge anim-pop"><img src="{logo_uri}" alt="EDUC·AI Innovación Educativa impulsada por IA Generativa" /></div>
        <h1 class="cover-title anim-up d1">Curaduría Didáctica con IA</h1>
        <p class="cover-sub anim-up d2">Guía práctica de <strong>Google NotebookLM</strong> para docentes de nivel medio y secundario: ordená tus apuntes, adaptá clases y creá recursos listos en minutos.</p>
        <div class="cover-chips anim-up d3">
          <span class="chip c-sage">1 · Organización</span>
          <span class="chip c-teal">2 · Prompting</span>
          <span class="chip c-amber">3 · Panel Studio</span>
        </div>
        <div class="cover-hint anim-up d4">Usá las flechas <strong>← →</strong> o <strong>▶ Narrar [P]</strong> · Hacé clic en las fichas para profundizar</div>
      </div>
      <div class="cover-right anim-scale d2">
        <svg viewBox="0 0 560 560" class="orbit-svg" aria-label="Flujo circular NotebookLM">
          <defs>
            <linearGradient id="gSage" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stop-color="#3D7A6E"/>
              <stop offset="100%" stop-color="#255249"/>
            </linearGradient>
          </defs>
          <circle cx="280" cy="280" r="210" fill="none" stroke="#CBD5E1" stroke-width="2" stroke-dasharray="10 10" class="spin-slow"/>
          <circle cx="280" cy="280" r="145" fill="none" stroke="#3D7A6E" stroke-opacity="0.25" stroke-width="2"/>
          <circle cx="280" cy="280" r="96" fill="url(#gSage)"/>
          <text x="280" y="272" text-anchor="middle" fill="#F8FAFC" font-size="24" font-weight="800">NotebookLM</text>
          <text x="280" y="302" text-anchor="middle" fill="#D1FAE5" font-size="16" font-weight="600">Contexto cerrado</text>
          <g class="orbit-node">
            <circle cx="280" cy="70" r="50" fill="#F8FAFC" stroke="#3D7A6E" stroke-width="4"/>
            <text x="280" y="65" text-anchor="middle" fill="#1E293B" font-size="17" font-weight="800">1. Orden</text>
            <text x="280" y="86" text-anchor="middle" fill="#475569" font-size="13">Fuentes y RAG</text>
          </g>
          <g class="orbit-node">
            <circle cx="462" cy="385" r="50" fill="#F8FAFC" stroke="#2D6A74" stroke-width="4"/>
            <text x="462" y="380" text-anchor="middle" fill="#1E293B" font-size="17" font-weight="800">2. Prompts</text>
            <text x="462" y="401" text-anchor="middle" fill="#475569" font-size="13">Adaptar texto</text>
          </g>
          <g class="orbit-node">
            <circle cx="98" cy="385" r="50" fill="#F8FAFC" stroke="#B45309" stroke-width="4"/>
            <text x="98" y="380" text-anchor="middle" fill="#1E293B" font-size="17" font-weight="800">3. Studio</text>
            <text x="98" y="401" text-anchor="middle" fill="#475569" font-size="13">Recursos listos</text>
          </g>
        </svg>
      </div>
    </div>
  </section>""")

    # Slide 2: Contexto cerrado (RAG)
    sections.append(f"""
  <section class="slide" data-slide="2">
    {header_bar("PARTE 1 · ORGANIZACIÓN", 2, total, logo_uri)}
    <h2 class="slide-title anim-up">Por qué NotebookLM no inventa como un chatbot abierto</h2>
    <p class="slide-lead anim-up d1">Trabaja en <strong>contexto cerrado (RAG)</strong>: lee solo tus fuentes cargadas y respalda cada respuesta con citas.</p>
    <div class="compare-row anim-up d2">
      <div class="cmp-card cmp-muted">
        <div class="cmp-head">Chatbot abierto</div>
        <div class="cmp-diagram">
          <span class="dot-pill">Internet abierta</span>
          <span class="arrow-txt">→</span>
          <span class="dot-pill">Mezcla temas</span>
          <span class="arrow-txt">→</span>
          <span class="dot-pill warn-pill">Riesgo de inventar</span>
        </div>
      </div>
      <div class="cmp-card cmp-accent">
        <div class="cmp-head">Google NotebookLM</div>
        <div class="cmp-diagram">
          <span class="dot-pill sage-pill">Solo tus fuentes</span>
          <span class="arrow-txt">→</span>
          <span class="dot-pill sage-pill">Cuaderno aislado</span>
          <span class="arrow-txt">→</span>
          <span class="dot-pill ok-pill">Citas verificables</span>
        </div>
      </div>
    </div>
    <div class="cards-3">
      <button class="info-card clickable anim-up d2" data-dd="rag">
        <div class="card-kicker">CONCEPTO CLAVE</div>
        <h3>Arquitectura RAG</h3>
        <p>Lee únicamente las fuentes del cuaderno actual, sin cruzar datos entre cursos ni navegar la web.</p>
        <span class="dd-cue">Ver detalle +</span>
      </button>
      <button class="info-card clickable anim-up d3" data-dd="citas">
        <div class="card-kicker">CONFIANZA</div>
        <h3>Citas verificables</h3>
        <p>Cada respuesta enlaza al pasaje exacto de tu documento, guía o transcripción de origen.</p>
        <span class="dd-cue">Ver detalle +</span>
      </button>
      <button class="info-card clickable anim-up d4" data-dd="drive">
        <div class="card-kicker">VIVO EN LA NUBE</div>
        <h3>Sincronización Drive</h3>
        <p>Al vincular Docs, Slides o Sheets, cualquier cambio en el original se actualiza solo en el cuaderno.</p>
        <span class="dd-cue">Ver detalle +</span>
      </button>
    </div>
  </section>""")

    # Slide 3: Límites y curaduría inicial
    sections.append(f"""
  <section class="slide" data-slide="3">
    {header_bar("PARTE 1 · ORGANIZACIÓN", 3, total, logo_uri)}
    <h2 class="slide-title anim-up">Capacidad y curaduría inicial sin desbordarte</h2>
    <p class="slide-lead anim-up d1">Ingresá a <strong>notebooklm.google</strong>, creá un cuaderno por curso o unidad y renombralo enseguida.</p>
    <div class="metrics-strip anim-up d2">
      <div class="metric-box">
        <div class="metric-num">100</div>
        <div class="metric-label">Cuadernos en plan gratuito</div>
      </div>
      <div class="metric-box">
        <div class="metric-num">50</div>
        <div class="metric-label">Fuentes por cuaderno (gratis)</div>
      </div>
      <div class="metric-box">
        <div class="metric-num">500k</div>
        <div class="metric-label">Palabras máx. o 200 MB/archivo</div>
      </div>
      <div class="metric-box">
        <div class="metric-num">1M</div>
        <div class="metric-label">Tokens de contexto total</div>
      </div>
    </div>
    <div class="cards-2-wide">
      <button class="info-card clickable accent-left anim-up d3" data-dd="gradual">
        <div class="card-kicker">REGLA 1</div>
        <h3>Empezá con 5 a 10 fuentes esenciales</h3>
        <p>Subir 50 archivos de golpe diluye las respuestas. Agregá documentos nuevos solo cuando detectes vacíos reales en el análisis.</p>
        <span class="dd-cue">Ver consejo práctico +</span>
      </button>
      <button class="info-card clickable accent-left anim-up d4" data-dd="primarias">
        <div class="card-kicker">REGLA 2</div>
        <h3>Priorizá fuentes primarias y cero duplicados</h3>
        <p>Diez documentos bien elegidos y con títulos claros superan a cuarenta resúmenes superpuestos que sesgan el peso de la IA.</p>
        <span class="dd-cue">Ver consejo práctico +</span>
      </button>
    </div>
    <div class="note-strip anim-up d4">Planes pagos amplían la cuota a 100, 300 o 500–600 fuentes por cuaderno. En cuentas escolares, TI puede requerir habilitación previa.</div>
  </section>""")

    # Slide 4: Source Pinning y orden a escala
    sections.append(f"""
  <section class="slide" data-slide="4">
    {header_bar("PARTE 1 · ORGANIZACIÓN", 4, total, logo_uri)}
    <h2 class="slide-title anim-up">Fijado selectivo y orden durante todo el año</h2>
    <p class="slide-lead anim-up d1">Usá las casillas para enfocar cada pregunta en un solo tema y ordená sin carpetas anidadas.</p>
    <div class="split-2">
      <div class="ui-mock anim-scale d2">
        <div class="mock-head">Fuentes del cuaderno · Unidad 2</div>
        <label class="mock-item checked"><input type="checkbox" checked disabled /> <span><strong>Programa oficial</strong> · Ciencias Sociales 3°</span></label>
        <label class="mock-item checked"><input type="checkbox" checked disabled /> <span><strong>Guía docente</strong> · Clase 4 y 5</span></label>
        <label class="mock-item"><input type="checkbox" disabled /> <span>Lectura optativa · Artículo complementario</span></label>
        <label class="mock-item"><input type="checkbox" disabled /> <span>Evaluación año anterior (referencia)</span></label>
        <div class="mock-foot">2 de 4 fuentes activas → respuesta focalizada</div>
      </div>
      <div class="stack-cards">
        <button class="info-card clickable anim-up d2" data-dd="pinning">
          <div class="card-kicker">PRECISIÓN</div>
          <h3>Source Pinning (casillas)</h3>
          <p>Activá o desactivá documentos al instante para consultar una sola unidad sin borrar ni mezclar contextos.</p>
          <span class="dd-cue">Cómo usarlo +</span>
        </button>
        <button class="info-card clickable anim-up d3" data-dd="escala">
          <div class="card-kicker">ESCALA</div>
          <h3>Colecciones, estrella y prefijos</h3>
          <p>Como no hay carpetas anidadas, combiná <strong>Colecciones</strong>, favoritos con estrella y prefijos como <code>CURSO:</code> o <code>DONE —</code>.</p>
          <span class="dd-cue">Ver ejemplo de nombres +</span>
        </button>
      </div>
    </div>
  </section>""")

    # Slide 5: Método de análisis en cuatro pasadas
    sections.append(f"""
  <section class="slide" data-slide="5">
    {header_bar("PARTE 1 · ORGANIZACIÓN", 5, total, logo_uri)}
    <h2 class="slide-title anim-up">Método de análisis en cuatro pasadas</h2>
    <p class="slide-lead anim-up d1">Un recorrido simple para auditar tus fuentes sin saturar una sola sesión de trabajo.</p>
    <div class="timeline-row anim-up d2">
      <div class="tl-line"></div>
      <button class="tl-step clickable" data-dd="pass1">
        <div class="tl-dot">1</div>
        <h3>Orientación</h3>
        <p>Revisar la <em>Guía del cuaderno</em> e identificar ejes centrales.</p>
        <span class="dd-cue">Detalle +</span>
      </button>
      <button class="tl-step clickable" data-dd="pass2">
        <div class="tl-dot">2</div>
        <h3>Profundización</h3>
        <p>Fijar fuentes clave y hacer preguntas por tema.</p>
        <span class="dd-cue">Detalle +</span>
      </button>
      <button class="tl-step clickable" data-dd="pass3">
        <div class="tl-dot">3</div>
        <h3>Síntesis</h3>
        <p>Cruzar argumentos y posturas entre autores.</p>
        <span class="dd-cue">Detalle +</span>
      </button>
      <button class="tl-step clickable tl-amber" data-dd="pass4">
        <div class="tl-dot dot-amber">4</div>
        <h3>Vacíos (Gaps)</h3>
        <p>Detectar qué contenidos faltan incorporar.</p>
        <span class="dd-cue">Detalle +</span>
      </button>
    </div>
    <div class="note-strip sage-strip anim-up d4">
      <strong>Tip de aula:</strong> Usá <em>cuadernos de comparación</em> cuando quieras evaluar dos posturas o bibliografías contrapuestas lado a lado.
    </div>
  </section>""")

    # Slide 6: Videos de YouTube y Audios
    sections.append(f"""
  <section class="slide" data-slide="6">
    {header_bar("PARTE 2 · PROMPTING", 6, total, logo_uri)}
    <h2 class="slide-title anim-up">De videos y audios grabados a texto de trabajo</h2>
    <p class="slide-lead anim-up d1">Convertí clases magistrales, entrevistas o videos educativos en material buscable y citable.</p>
    <div class="split-2">
      <button class="media-card clickable anim-up d2" data-dd="yt">
        <div class="media-icon icon-sage">▶</div>
        <h3>Videos de YouTube</h3>
        <ul>
          <li>Pegás una URL pública con subtítulos (automáticos o humanos).</li>
          <li>Extrae transcripción completa, título, canal y descripción.</li>
          <li>Genera citas en línea con <strong>marcas de tiempo</strong>.</li>
        </ul>
        <div class="limit-tag">Límite: no lee gráficos sin narración ni videos privados.</div>
        <span class="dd-cue">Ver más +</span>
      </button>
      <button class="media-card clickable anim-up d3" data-dd="audio">
        <div class="media-icon icon-teal">♪</div>
        <h3>Archivos de audio</h3>
        <ul>
          <li>Admite grabaciones en <strong>MP3, WAV o M4A</strong>.</li>
          <li>Peso máximo de hasta <strong>200 MB</strong> por archivo.</li>
          <li>Transcribe clases grabadas para buscar conceptos clave al instante.</li>
        </ul>
        <div class="limit-tag ok-tag">Ahorra escuchar toda la grabación para armar guías.</div>
        <span class="dd-cue">Ver más +</span>
      </button>
    </div>
  </section>""")

    # Slide 7: Semáforo de formatos
    sections.append(f"""
  <section class="slide" data-slide="7">
    {header_bar("PARTE 2 · PROMPTING", 7, total, logo_uri)}
    <h2 class="slide-title anim-up">Semáforo de formatos: qué entra bien y qué cuidar</h2>
    <p class="slide-lead anim-up d1">Hacé clic en cada fila para ver el límite exacto y cómo evitar fallas al subir material.</p>
    <div class="fmt-table anim-up d2">
      <button class="fmt-row clickable" data-dd="fmt_gw">
        <span class="badge-dot bg-ok">Excelente</span>
        <span class="fmt-name">Google Workspace (Docs, Slides, Sheets)</span>
        <span class="fmt-desc">Sincronización en vivo desde Drive · 500k palabras / 100 slides / 100k tokens</span>
        <span class="dd-cue">+</span>
      </button>
      <button class="fmt-row clickable" data-dd="fmt_doc">
        <span class="badge-dot bg-ok">Buena</span>
        <span class="fmt-name">PDF, DOCX, PPTX, TXT, Markdown, ePub</span>
        <span class="fmt-desc">Ideal si el PDF es de texto · Se degrada en escaneos o diagramas complejos</span>
        <span class="dd-cue">+</span>
      </button>
      <button class="fmt-row clickable" data-dd="fmt_ocr">
        <span class="badge-dot bg-mid">Reciente</span>
        <span class="fmt-name">Imágenes (JPG, PNG, GIF) y datos CSV</span>
        <span class="fmt-desc">Incluye OCR para fotos de fichas o pizarrones y lectura directa de CSV</span>
        <span class="dd-cue">+</span>
      </button>
      <button class="fmt-row clickable" data-dd="fmt_web">
        <span class="badge-dot bg-warn">Cuidado</span>
        <span class="fmt-name">Páginas web (URLs públicas)</span>
        <span class="fmt-desc">Falla ante paywalls, claves o JS pesado → guardá como PDF o pegá el texto</span>
        <span class="dd-cue">+</span>
      </button>
    </div>
  </section>""")

    # Slide 8: Prompting 10k y Notas Plantilla
    sections.append(f"""
  <section class="slide" data-slide="8">
    {header_bar("PARTE 2 · PROMPTING", 8, total, logo_uri)}
    <h2 class="slide-title anim-up">Prompts largos, Notas Plantilla y actualización viva</h2>
    <p class="slide-lead anim-up d1">Pasamos de 500 a <strong>10.000 caracteres por mensaje</strong>, con historial persistente entre sesiones.</p>
    <div class="flow-strip anim-up d2">
      <div class="flow-box">
        <div class="flow-step">1</div>
        <h4>Fuente en Drive</h4>
        <p>Modificás tu apunte original y se sincroniza solo.</p>
      </div>
      <div class="flow-arrow">➜</div>
      <button class="flow-box clickable" data-dd="plantilla">
        <div class="flow-step">2</div>
        <h4>Nota Plantilla</h4>
        <p>Fijás la estructura exacta: idea central, cita, límite y práctica.</p>
        <span class="dd-cue">Ver ejemplo +</span>
      </button>
      <div class="flow-arrow">➜</div>
      <div class="flow-box">
        <div class="flow-step">3</div>
        <h4>Chat dirigido (10k)</h4>
        <p>Adaptás tono, nivel de 1° a 6° año o debate puntual.</p>
      </div>
      <div class="flow-arrow">➜</div>
      <button class="flow-box clickable" data-dd="moodle">
        <div class="flow-step">4</div>
        <h4>Moodle listo</h4>
        <p>Pasás el texto limpio a bancos GIFT/XML o SCORM.</p>
        <span class="dd-cue">Ver cómo +</span>
      </button>
    </div>
    <div class="note-strip anim-up d4">Sin reconstruir el cuaderno: combiná sincronización de Drive + pasada 4 de vacíos para mantener tu materia al día todo el año.</div>
  </section>""")

    # Slide 9: Panel Studio
    sections.append(f"""
  <section class="slide" data-slide="9">
    {header_bar("PARTE 3 · PANEL STUDIO", 9, total, logo_uri)}
    <h2 class="slide-title anim-up">Panel Studio: recursos de clase listos en un clic</h2>
    <p class="slide-lead anim-up d1">Cruzá tus grabaciones, apuntes y PDFs para producir materiales variados y exportables.</p>
    <div class="cards-4">
      <button class="studio-card clickable anim-up d1" data-dd="st_guias">
        <div class="st-icon">📘</div>
        <h3>Guías y Flashcards</h3>
        <p>Study Guides, glosarios y tarjetas pregunta-respuesta exportables a <strong>CSV</strong>.</p>
        <span class="dd-cue">Detalle +</span>
      </button>
      <button class="studio-card clickable anim-up d2" data-dd="st_docs">
        <div class="st-icon">📄</div>
        <h3>Briefing y FAQ</h3>
        <p>Resúmenes ejecutivos, preguntas frecuentes y tablas de contenido temáticas.</p>
        <span class="dd-cue">Detalle +</span>
      </button>
      <button class="studio-card clickable anim-up d3" data-dd="st_vis">
        <div class="st-icon">🗺</div>
        <h3>Piezas visuales</h3>
        <p>Mapas mentales, líneas de tiempo e infografías configurables por nivel.</p>
        <span class="dd-cue">Detalle +</span>
      </button>
      <button class="studio-card clickable anim-up d4" data-dd="st_eval">
        <div class="st-icon">🎧</div>
        <h3>Quiz, Slides y Media</h3>
        <p>Quiz, Slide Decks (PPTX/PDF), tablas (Sheets) y Audio/Video Overviews.</p>
        <span class="dd-cue">Detalle +</span>
      </button>
    </div>
    <div class="export-bar anim-up d4">
      <span><strong>Exportación directa:</strong> Reportes → Google Docs · Tablas → Google Sheets · Flashcards → CSV · Slides → PPTX / PDF</span>
      <span class="export-warn">Sin exportación masiva automática ni exportación nativa de Quiz/chats.</span>
    </div>
  </section>""")

    # Slide 10: Micro-quiz interactivo y cierre
    quiz_cards = []
    for idx, q in enumerate(QUIZ_QUESTIONS):
        opts = "".join(
            f'<button class="q-opt" data-q="{idx}" data-o="{oi}">{opt}</button>'
            for oi, opt in enumerate(q["options"])
        )
        quiz_cards.append(f"""
        <div class="quiz-card anim-up d{idx+1}" id="qcard-{idx}">
          <div class="q-text">{q["q"]}</div>
          <div class="q-opts">{opts}</div>
          <div class="q-fb" id="qfb-{idx}"></div>
        </div>""")

    sections.append(f"""
  <section class="slide" data-slide="10">
    {header_bar("CIERRE INTERACTIVO", 10, total, logo_uri)}
    <div class="quiz-head anim-up">
      <h2 class="slide-title" style="margin:0;">Micro-quiz de repaso</h2>
      <div class="score-pill" id="quizScore">Puntaje: 0 / 4</div>
    </div>
    <div class="quiz-grid">
      {"".join(quiz_cards)}
    </div>
    <div class="close-banner anim-up d4">
      <img src="{logo_uri}" alt="EDUC·AI" class="close-logo" />
      <img src="{social_uri}" alt="Comunidad EDUC·AI" class="close-social" />
      <div class="close-text"><strong>¡Listo para probarlo en tu próxima unidad!</strong><br/>Empezá con 5 fuentes esenciales y una Nota Plantilla.</div>
    </div>
  </section>""")

    return "\n".join(sections)


def build_html(audio_map: dict[int, str], logo_uri: str, social_uri: str) -> str:
    slides_html = build_slides_html(logo_uri, social_uri)
    scripts_json = json.dumps(
        {str(s["id"]): {"title": s["menu_title"], "part": s["part"], "text": s["narration"]} for s in SLIDES},
        ensure_ascii=False,
    )
    audio_json = json.dumps({str(k): v for k, v in audio_map.items()})
    dd_json = json.dumps(DRILLDOWNS, ensure_ascii=False)
    quiz_json = json.dumps(
        [{"correct": q["correct"], "why": q["why"]} for q in QUIZ_QUESTIONS],
        ensure_ascii=False,
    )
    menu_items = "".join(
        f'<button class="menu-item" data-go="{s["id"]}"><span class="mi-num">{s["id"]:02d}</span><span class="mi-body"><strong>{s["menu_title"]}</strong><small>{s["part"]}</small></span></button>'
        for s in SLIDES
    )

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Curaduría Didáctica con IA · Google NotebookLM</title>
<style>
  :root {{
    --bg: #F1F4F8;
    --card: #F8FAFC;
    --ink: #1E293B;
    --muted: #475569;
    --line: #CBD5E1;
    --sage: #3D7A6E;
    --sage-dark: #28564D;
    --sage-soft: #E3EFEA;
    --teal: #2D6A74;
    --amber: #B45309;
    --amber-soft: #FEF3C7;
    --ok: #15803D;
    --ok-soft: #DCFCE7;
    --warn: #B91C1C;
    --warn-soft: #FEE2E2;
    --shadow: 0 12px 32px rgba(30, 41, 59, 0.08);
    --shadow-hover: 0 18px 38px rgba(61, 122, 110, 0.16);
  }}
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0; padding: 0; width: 100%; height: 100%;
    background: #DCE3EC;
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    color: var(--ink);
    overflow: hidden;
  }}
  .viewport {{
    width: 100vw; height: 100vh;
    display: flex; align-items: center; justify-content: center;
    position: relative;
  }}
  .stage {{
    width: 1920px; height: 1080px;
    background:
      radial-gradient(circle at 92% 8%, rgba(61,122,110,0.09), transparent 36%),
      radial-gradient(circle at 6% 92%, rgba(180,83,9,0.06), transparent 32%),
      var(--bg);
    position: relative;
    overflow: hidden;
    transform-origin: center center;
    box-shadow: 0 24px 80px rgba(15, 23, 42, 0.25);
  }}
  .slide {{
    position: absolute; inset: 0;
    padding: 46px 76px 104px 76px;
    display: flex; flex-direction: column;
    opacity: 0; visibility: hidden; pointer-events: none;
    transform: translateY(18px) scale(0.99);
    transition: opacity 0.35s ease, transform 0.35s cubic-bezier(.22,.8,.26,1), visibility 0.35s;
  }}
  .slide.active {{
    opacity: 1; visibility: visible; pointer-events: auto;
    transform: translateY(0) scale(1);
  }}

  /* Energetic entrance animations */
  .slide.active .anim-up {{ animation: riseIn 0.55s cubic-bezier(.16,1.12,.36,1) both; }}
  .slide.active .anim-pop {{ animation: popIn 0.5s cubic-bezier(.2,1.28,.4,1) both; }}
  .slide.active .anim-scale {{ animation: scaleIn 0.6s cubic-bezier(.18,1.1,.3,1) both; }}
  .d1 {{ animation-delay: 0.08s !important; }}
  .d2 {{ animation-delay: 0.16s !important; }}
  .d3 {{ animation-delay: 0.24s !important; }}
  .d4 {{ animation-delay: 0.32s !important; }}
  @keyframes riseIn {{
    from {{ opacity: 0; transform: translateY(28px); }}
    to {{ opacity: 1; transform: translateY(0); }}
  }}
  @keyframes popIn {{
    from {{ opacity: 0; transform: scale(0.86); }}
    to {{ opacity: 1; transform: scale(1); }}
  }}
  @keyframes scaleIn {{
    from {{ opacity: 0; transform: scale(0.9) rotate(-2deg); }}
    to {{ opacity: 1; transform: scale(1) rotate(0); }}
  }}
  .spin-slow {{
    transform-origin: 280px 280px;
    animation: slowSpin 38s linear infinite;
  }}
  @keyframes slowSpin {{ to {{ transform: rotate(360deg); }} }}

  /* Header */
  .slide-header {{
    display: flex; align-items: center; justify-content: space-between;
    margin-bottom: 24px;
  }}
  .part-pill {{
    background: var(--sage-soft); color: var(--sage-dark);
    font-weight: 800; font-size: 16px; letter-spacing: 0.08em;
    padding: 9px 18px; border-radius: 999px;
    border: 1.5px solid rgba(61,122,110,0.28);
  }}
  .header-right {{ display: flex; align-items: center; gap: 18px; }}
  .hdr-logo {{ height: 42px; width: auto; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.06); }}
  .slide-counter {{ font-size: 20px; font-weight: 800; color: var(--muted); font-variant-numeric: tabular-nums; }}

  .slide-title {{
    font-size: 54px; line-height: 1.08; margin: 0 0 12px 0;
    font-weight: 800; letter-spacing: -0.02em; color: var(--ink);
  }}
  .slide-lead {{
    font-size: 26px; color: var(--muted); margin: 0 0 32px 0; max-width: 1520px;
  }}

  /* Cover */
  .s-cover {{ justify-content: center; padding-bottom: 96px; }}
  .cover-grid {{ display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 56px; align-items: center; }}
  .brand-badge img {{ height: 92px; width: auto; border-radius: 14px; box-shadow: var(--shadow); margin-bottom: 28px; }}
  .cover-title {{ font-size: 76px; line-height: 1.02; margin: 0 0 20px 0; font-weight: 900; letter-spacing: -0.03em; color: var(--ink); }}
  .cover-sub {{ font-size: 29px; line-height: 1.42; color: var(--muted); margin: 0 0 32px 0; max-width: 820px; }}
  .cover-chips {{ display: flex; gap: 14px; flex-wrap: wrap; margin-bottom: 30px; }}
  .chip {{ padding: 12px 24px; border-radius: 999px; font-weight: 800; font-size: 20px; }}
  .c-sage {{ background: var(--sage); color: #F8FAFC; }}
  .c-teal {{ background: var(--teal); color: #F8FAFC; }}
  .c-amber {{ background: var(--amber); color: #F8FAFC; }}
  .cover-hint {{ font-size: 20px; color: var(--muted); }}
  .orbit-svg {{ width: 100%; max-width: 560px; display: block; margin: 0 auto; filter: drop-shadow(0 16px 32px rgba(30,41,59,0.08)); }}

  /* Shared cards */
  .cards-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 26px; margin-top: 26px; }}
  .cards-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 24px; }}
  .cards-2-wide {{ display: grid; grid-template-columns: 1fr 1fr; gap: 28px; margin-top: 28px; }}
  .split-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 36px; align-items: stretch; }}
  .stack-cards {{ display: flex; flex-direction: column; gap: 24px; justify-content: center; }}

  .info-card, .studio-card, .media-card, .tl-step, .fmt-row, .flow-box {{
    text-align: left; font-family: inherit;
    background: var(--card); border: 2px solid var(--line);
    border-radius: 20px; padding: 28px;
    box-shadow: var(--shadow);
    color: var(--ink);
  }}
  .clickable {{ cursor: pointer; transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease; }}
  .clickable:hover {{ transform: translateY(-6px) scale(1.01); border-color: var(--sage); box-shadow: var(--shadow-hover); }}
  .clickable:focus-visible {{ outline: 4px solid var(--sage); outline-offset: 2px; }}

  .card-kicker {{ font-size: 15px; font-weight: 800; letter-spacing: 0.08em; color: var(--sage); margin-bottom: 10px; }}
  .info-card h3, .studio-card h3, .media-card h3, .tl-step h3 {{ font-size: 29px; margin: 0 0 12px 0; font-weight: 800; }}
  .info-card p, .studio-card p, .tl-step p {{ font-size: 22px; line-height: 1.45; color: var(--muted); margin: 0 0 16px 0; }}
  .accent-left {{ border-left: 8px solid var(--sage); }}
  .dd-cue {{ display: inline-block; font-size: 16px; font-weight: 800; color: var(--sage); background: var(--sage-soft); padding: 6px 14px; border-radius: 999px; }}

  /* Compare row */
  .compare-row {{ display: grid; grid-template-columns: 1fr 1fr; gap: 26px; }}
  .cmp-card {{ border-radius: 20px; padding: 24px 28px; border: 2px solid var(--line); background: var(--card); box-shadow: var(--shadow); }}
  .cmp-accent {{ border-color: var(--sage); background: #EFF6F4; }}
  .cmp-head {{ font-size: 22px; font-weight: 800; margin-bottom: 16px; color: var(--ink); }}
  .cmp-diagram {{ display: flex; align-items: center; gap: 14px; flex-wrap: wrap; }}
  .dot-pill {{ font-size: 19px; font-weight: 700; padding: 10px 18px; border-radius: 12px; background: #E2E8F0; color: var(--ink); }}
  .sage-pill {{ background: var(--sage); color: #F8FAFC; }}
  .ok-pill {{ background: var(--ok-soft); color: var(--ok); border: 1.5px solid #86EFAC; }}
  .warn-pill {{ background: var(--warn-soft); color: var(--warn); border: 1.5px solid #FCA5A5; }}
  .arrow-txt {{ font-size: 24px; font-weight: 900; color: var(--muted); }}

  /* Metrics */
  .metrics-strip {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 22px; }}
  .metric-box {{ background: var(--card); border: 2px solid var(--line); border-top: 6px solid var(--sage); border-radius: 18px; padding: 26px; text-align: center; box-shadow: var(--shadow); }}
  .metric-num {{ font-size: 58px; font-weight: 900; color: var(--sage-dark); line-height: 1; font-variant-numeric: tabular-nums; }}
  .metric-label {{ font-size: 20px; font-weight: 600; color: var(--muted); margin-top: 10px; }}

  .note-strip {{
    margin-top: 26px; padding: 18px 26px; border-radius: 14px;
    background: #E2E8F0; color: var(--ink); font-size: 21px; font-weight: 600;
  }}
  .sage-strip {{ background: var(--sage-soft); color: var(--sage-dark); border-left: 6px solid var(--sage); }}

  /* UI Mock (Source Pinning) */
  .ui-mock {{
    background: var(--card); border: 2px solid var(--sage); border-radius: 22px;
    padding: 30px; box-shadow: var(--shadow); display: flex; flex-direction: column; gap: 16px; justify-content: center;
  }}
  .mock-head {{ font-size: 22px; font-weight: 800; color: var(--sage-dark); border-bottom: 2px solid var(--line); padding-bottom: 12px; }}
  .mock-item {{ display: flex; align-items: center; gap: 16px; font-size: 22px; padding: 16px 20px; border-radius: 14px; background: #F1F5F9; color: var(--muted); }}
  .mock-item.checked {{ background: var(--sage-soft); color: var(--ink); border: 1.5px solid rgba(61,122,110,0.4); }}
  .mock-item input {{ width: 24px; height: 24px; accent-color: var(--sage); }}
  .mock-foot {{ margin-top: 6px; font-size: 19px; font-weight: 800; color: var(--sage); text-align: right; }}

  /* Timeline */
  .timeline-row {{ position: relative; display: grid; grid-template-columns: repeat(4, 1fr); gap: 24px; margin-top: 40px; padding-top: 16px; }}
  .tl-line {{ position: absolute; left: 80px; right: 80px; top: 52px; height: 6px; background: linear-gradient(90deg, var(--sage), var(--teal), var(--amber)); border-radius: 999px; z-index: 0; }}
  .tl-step {{ position: relative; z-index: 1; padding-top: 32px; }}
  .tl-dot {{ width: 64px; height: 64px; border-radius: 50%; background: var(--sage); color: #fff; font-size: 30px; font-weight: 900; display: flex; align-items: center; justify-content: center; margin-bottom: 20px; box-shadow: 0 8px 20px rgba(61,122,110,0.3); }}
  .dot-amber {{ background: var(--amber); box-shadow: 0 8px 20px rgba(180,83,9,0.3); }}
  .tl-amber {{ border-color: rgba(180,83,9,0.4); }}

  /* Media cards */
  .media-card {{ display: flex; flex-direction: column; padding: 36px; }}
  .media-icon {{ width: 72px; height: 72px; border-radius: 18px; display: flex; align-items: center; justify-content: center; color: #fff; font-size: 34px; font-weight: 900; margin-bottom: 20px; }}
  .icon-sage {{ background: var(--sage); }}
  .icon-teal {{ background: var(--teal); }}
  .media-card ul {{ font-size: 24px; line-height: 1.5; color: var(--muted); padding-left: 28px; margin: 0 0 22px 0; }}
  .media-card li {{ margin-bottom: 10px; }}
  .limit-tag {{ font-size: 19px; font-weight: 700; padding: 12px 18px; border-radius: 12px; background: var(--amber-soft); color: #92400E; margin-bottom: 18px; }}
  .ok-tag {{ background: var(--ok-soft); color: var(--ok); }}

  /* Format table */
  .fmt-table {{ display: flex; flex-direction: column; gap: 18px; margin-top: 8px; }}
  .fmt-row {{ display: grid; grid-template-columns: 160px 1.1fr 1.6fr 54px; gap: 22px; align-items: center; padding: 26px 30px; }}
  .badge-dot {{ text-align: center; font-size: 18px; font-weight: 800; padding: 10px 14px; border-radius: 999px; }}
  .bg-ok {{ background: var(--ok-soft); color: var(--ok); }}
  .bg-mid {{ background: var(--sage-soft); color: var(--sage-dark); }}
  .bg-warn {{ background: var(--amber-soft); color: #92400E; }}
  .fmt-name {{ font-size: 26px; font-weight: 800; color: var(--ink); }}
  .fmt-desc {{ font-size: 22px; color: var(--muted); }}

  /* Flow strip */
  .flow-strip {{ display: grid; grid-template-columns: 1fr 48px 1fr 48px 1fr 48px 1fr; align-items: stretch; gap: 12px; margin-top: 24px; }}
  .flow-box {{ display: flex; flex-direction: column; justify-content: flex-start; padding: 28px; }}
  .flow-step {{ width: 46px; height: 46px; border-radius: 12px; background: var(--sage); color: #fff; font-weight: 900; font-size: 22px; display: flex; align-items: center; justify-content: center; margin-bottom: 16px; }}
  .flow-box h4 {{ font-size: 26px; margin: 0 0 10px 0; }}
  .flow-box p {{ font-size: 21px; line-height: 1.42; color: var(--muted); margin: 0 0 16px 0; }}
  .flow-arrow {{ display: flex; align-items: center; justify-content: center; font-size: 36px; font-weight: 900; color: var(--sage); }}

  /* Studio */
  .studio-card {{ display: flex; flex-direction: column; padding: 30px; min-height: 360px; }}
  .st-icon {{ font-size: 46px; margin-bottom: 16px; }}
  .export-bar {{
    margin-top: 28px; padding: 20px 28px; border-radius: 16px;
    background: var(--card); border: 2px solid var(--line);
    display: flex; justify-content: space-between; align-items: center; gap: 20px;
    font-size: 20px;
  }}
  .export-warn {{ color: #92400E; background: var(--amber-soft); padding: 8px 16px; border-radius: 10px; font-weight: 700; font-size: 18px; }}

  /* Quiz */
  .quiz-head {{ display: flex; align-items: center; justify-content: space-between; margin-bottom: 20px; }}
  .score-pill {{ font-size: 24px; font-weight: 900; background: var(--sage); color: #fff; padding: 12px 26px; border-radius: 999px; font-variant-numeric: tabular-nums; }}
  .quiz-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }}
  .quiz-card {{ background: var(--card); border: 2px solid var(--line); border-radius: 18px; padding: 20px 24px; box-shadow: var(--shadow); }}
  .q-text {{ font-size: 21px; font-weight: 800; margin-bottom: 12px; color: var(--ink); }}
  .q-opts {{ display: flex; flex-direction: column; gap: 8px; }}
  .q-opt {{
    text-align: left; font-family: inherit; font-size: 18px; font-weight: 600;
    padding: 10px 14px; border-radius: 10px; border: 1.5px solid var(--line);
    background: #F1F5F9; color: var(--ink); cursor: pointer;
    transition: all 0.16s ease;
  }}
  .q-opt:hover:not(:disabled) {{ border-color: var(--sage); background: var(--sage-soft); }}
  .q-opt.correct {{ background: var(--ok-soft); border-color: var(--ok); color: var(--ok); font-weight: 800; }}
  .q-opt.wrong {{ background: var(--warn-soft); border-color: var(--warn); color: var(--warn); }}
  .q-fb {{ margin-top: 10px; font-size: 17px; font-weight: 700; min-height: 22px; color: var(--sage-dark); }}
  .close-banner {{
    margin-top: 18px; padding: 14px 24px; border-radius: 16px;
    background: var(--card); border: 2px solid var(--sage);
    display: flex; align-items: center; gap: 22px;
  }}
  .close-logo {{ height: 50px; width: auto; border-radius: 8px; }}
  .close-social {{ height: 50px; width: auto; border-radius: 8px; }}
  .close-text {{ font-size: 19px; color: var(--muted); }}

  /* Controls dock */
  .dock {{
    position: absolute; left: 0; right: 0; bottom: 0; height: 76px;
    background: rgba(30, 41, 59, 0.96); color: #F8FAFC;
    display: flex; align-items: center; justify-content: space-between;
    padding: 0 34px; gap: 14px; z-index: 40;
  }}
  .audio-progress {{ position: absolute; left: 0; top: 0; height: 4px; width: 0%; background: #5EEAD4; transition: width 0.12s linear; }}
  .dock-group {{ display: flex; align-items: center; gap: 10px; }}
  .ctrl-btn {{
    font-family: inherit; font-size: 16px; font-weight: 700;
    background: rgba(255,255,255,0.12); color: #F8FAFC;
    border: 1px solid rgba(255,255,255,0.22); border-radius: 10px;
    padding: 10px 16px; cursor: pointer; transition: background 0.16s;
  }}
  .ctrl-btn:hover {{ background: rgba(255,255,255,0.24); }}
  .ctrl-btn.active {{ background: var(--sage); border-color: #5EEAD4; }}
  .ctrl-btn.play-main {{ background: var(--sage); padding: 10px 22px; }}
  .dock-select {{
    font-family: inherit; font-size: 15px; font-weight: 700;
    background: #0F172A; color: #F8FAFC; border: 1px solid rgba(255,255,255,0.25);
    border-radius: 10px; padding: 9px 10px; cursor: pointer;
  }}
  .dock-status {{ font-size: 16px; font-weight: 700; color: #CBD5E1; font-variant-numeric: tabular-nums; min-width: 110px; text-align: center; }}

  /* Subtitles */
  .subtitles {{
    position: absolute; left: 160px; right: 160px; bottom: 92px;
    background: rgba(15, 23, 42, 0.9); color: #FFFFFF;
    font-size: 26px; font-weight: 600; line-height: 1.35;
    text-align: center; padding: 14px 28px; border-radius: 14px;
    display: none; z-index: 35; box-shadow: 0 10px 30px rgba(0,0,0,0.25);
  }}
  .subtitles.show {{ display: block; }}

  /* Overlays: Script, Menu, Drilldown */
  .overlay-bg {{
    position: absolute; inset: 0; background: rgba(15, 23, 42, 0.45);
    display: none; align-items: center; justify-content: center; z-index: 60;
  }}
  .overlay-bg.show {{ display: flex; }}
  .modal-card {{
    background: var(--card); color: var(--ink); width: 760px; max-width: 90%;
    border-radius: 24px; padding: 38px 42px; box-shadow: 0 28px 80px rgba(0,0,0,0.3);
    border-top: 8px solid var(--sage);
  }}
  .modal-tag {{ font-size: 15px; font-weight: 800; letter-spacing: 0.08em; color: var(--sage); margin-bottom: 10px; }}
  .modal-title {{ font-size: 36px; margin: 0 0 14px 0; font-weight: 900; }}
  .modal-body {{ font-size: 24px; line-height: 1.5; color: var(--muted); margin: 0 0 18px 0; }}
  .modal-tip {{ font-size: 20px; background: var(--sage-soft); color: var(--sage-dark); padding: 14px 18px; border-radius: 12px; font-weight: 700; margin-bottom: 24px; }}
  .modal-close {{
    font-family: inherit; font-size: 18px; font-weight: 800;
    background: var(--sage); color: #fff; border: none; border-radius: 12px;
    padding: 12px 26px; cursor: pointer;
  }}

  .side-panel {{
    position: absolute; top: 0; right: 0; bottom: 76px; width: 520px;
    background: var(--card); border-left: 3px solid var(--sage);
    box-shadow: -12px 0 40px rgba(15,23,42,0.18);
    padding: 30px; overflow-y: auto; z-index: 50;
    transform: translateX(100%); transition: transform 0.28s ease;
  }}
  .side-panel.show {{ transform: translateX(0); }}
  .panel-head {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }}
  .panel-head h3 {{ margin: 0; font-size: 26px; color: var(--sage-dark); }}
  .panel-body {{ font-size: 22px; line-height: 1.55; color: var(--ink); }}

  .menu-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 14px; }}
  .menu-item {{
    display: flex; align-items: center; gap: 14px; text-align: left; font-family: inherit;
    background: #F1F5F9; border: 2px solid var(--line); border-radius: 14px; padding: 14px 16px;
    cursor: pointer; color: var(--ink);
  }}
  .menu-item:hover {{ border-color: var(--sage); background: var(--sage-soft); }}
  .mi-num {{ font-size: 22px; font-weight: 900; color: var(--sage); min-width: 36px; }}
  .mi-body strong {{ display: block; font-size: 19px; }}
  .mi-body small {{ color: var(--muted); font-size: 14px; font-weight: 700; }}

  @media (prefers-reduced-motion: reduce) {{
    *, *::before, *::after {{ animation: none !important; transition: none !important; }}
  }}
  @media print {{
    body, html {{ background: #fff; overflow: visible; height: auto; }}
    .viewport {{ display: block; width: auto; height: auto; }}
    .stage {{ transform: none !important; box-shadow: none; width: 100%; height: auto; }}
    .slide {{ position: relative; opacity: 1 !important; visibility: visible !important; page-break-after: always; transform: none !important; height: 100vh; }}
    .dock, .subtitles, .side-panel, .overlay-bg {{ display: none !important; }}
  }}
</style>
</head>
<body>
<div class="viewport">
  <main class="stage" id="stage">
    {slides_html}

    <div class="subtitles" id="subtitles"></div>

    <aside class="side-panel" id="scriptPanel" aria-label="Guión de locución">
      <div class="panel-head">
        <h3>Guión de la diapositiva</h3>
        <button class="modal-close" id="closeScript">Cerrar</button>
      </div>
      <div class="panel-body" id="scriptText"></div>
    </aside>

    <div class="overlay-bg" id="ddModal">
      <div class="modal-card">
        <div class="modal-tag" id="ddTag"></div>
        <h3 class="modal-title" id="ddTitle"></h3>
        <p class="modal-body" id="ddBody"></p>
        <div class="modal-tip" id="ddTip"></div>
        <button class="modal-close" id="ddClose">Entendido</button>
      </div>
    </div>

    <div class="overlay-bg" id="menuModal">
      <div class="modal-card" style="width:920px;">
        <div class="panel-head">
          <h3 class="modal-title" style="margin:0;">Índice rápido (M)</h3>
          <button class="modal-close" id="menuClose">Cerrar</button>
        </div>
        <div class="menu-grid">{menu_items}</div>
      </div>
    </div>

    <nav class="dock" aria-label="Controles de presentación">
      <div class="audio-progress" id="audioProgress"></div>
      <div class="dock-group">
        <button class="ctrl-btn" id="prevBtn">◀ Anterior</button>
        <button class="ctrl-btn play-main" id="playBtn">▶ Narrar [P]</button>
        <button class="ctrl-btn" id="nextBtn">Siguiente ▶</button>
      </div>
      <div class="dock-status" id="slideStatus">1 / {len(SLIDES)}</div>
      <div class="dock-group">
        <select class="dock-select" id="speedSel" title="Velocidad de narración">
          <option value="0.9">0.9x</option>
          <option value="1" selected>1.0x</option>
          <option value="1.15">1.15x</option>
          <option value="1.25">1.25x</option>
        </select>
        <button class="ctrl-btn active" id="autoBtn">Auto ✓</button>
        <button class="ctrl-btn" id="subBtn">Subtítulos [S]</button>
        <button class="ctrl-btn" id="scriptBtn">Guión [G]</button>
        <button class="ctrl-btn" id="menuBtn">Índice [M]</button>
        <button class="ctrl-btn" id="sfxBtn">SFX: ON</button>
      </div>
    </nav>
  </main>
</div>

<audio id="narrAudio" preload="none"></audio>

<script>
const SCRIPTS = {scripts_json};
const AUDIO_DATA = {audio_json};
const DRILLDOWNS = {dd_json};
const QUIZ_META = {quiz_json};

const stage = document.getElementById('stage');
const slides = Array.from(document.querySelectorAll('.slide'));
const total = slides.length;
const audio = document.getElementById('narrAudio');
const playBtn = document.getElementById('playBtn');
const autoBtn = document.getElementById('autoBtn');
const subBtn = document.getElementById('subBtn');
const scriptBtn = document.getElementById('scriptBtn');
const menuBtn = document.getElementById('menuBtn');
const sfxBtn = document.getElementById('sfxBtn');
const speedSel = document.getElementById('speedSel');
const subtitles = document.getElementById('subtitles');
const scriptPanel = document.getElementById('scriptPanel');
const scriptText = document.getElementById('scriptText');
const slideStatus = document.getElementById('slideStatus');
const audioProgress = document.getElementById('audioProgress');
const ddModal = document.getElementById('ddModal');
const menuModal = document.getElementById('menuModal');

let current = 1;
let autoAdvance = true;
let subsOn = false;
let sfxOn = true;
let audioCtx = null;
const answered = new Set();
let score = 0;

function fitStage() {{
  const s = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
  stage.style.transform = `scale(${{s}})`;
}}
window.addEventListener('resize', fitStage);
fitStage();

function playSfx(type) {{
  if (!sfxOn) return;
  try {{
    if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.connect(gain); gain.connect(audioCtx.destination);
    const now = audioCtx.currentTime;
    if (type === 'click') {{
      osc.frequency.setValueAtTime(520, now);
      gain.gain.setValueAtTime(0.06, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.06);
      osc.start(now); osc.stop(now + 0.07);
    }} else if (type === 'slide') {{
      osc.frequency.setValueAtTime(340, now);
      osc.frequency.exponentialRampToValueAtTime(480, now + 0.07);
      gain.gain.setValueAtTime(0.05, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.08);
      osc.start(now); osc.stop(now + 0.09);
    }} else if (type === 'ok') {{
      osc.frequency.setValueAtTime(587, now);
      osc.frequency.setValueAtTime(880, now + 0.07);
      gain.gain.setValueAtTime(0.08, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.2);
      osc.start(now); osc.stop(now + 0.22);
    }} else if (type === 'bad') {{
      osc.frequency.setValueAtTime(220, now);
      osc.frequency.exponentialRampToValueAtTime(160, now + 0.14);
      gain.gain.setValueAtTime(0.07, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.16);
      osc.start(now); osc.stop(now + 0.18);
    }}
  }} catch (e) {{}}
}}

function splitSentences(text) {{
  return text.split(/(?<=[.,;:])\\s+/).filter(Boolean);
}}

function updateSubtitle() {{
  if (!subsOn) {{ subtitles.classList.remove('show'); return; }}
  const info = SCRIPTS[String(current)];
  if (!info) return;
  const parts = splitSentences(info.text);
  if (!audio.duration || isNaN(audio.duration)) {{
    subtitles.textContent = parts[0] || info.text;
  }} else {{
    const idx = Math.min(parts.length - 1, Math.floor((audio.currentTime / audio.duration) * parts.length));
    subtitles.textContent = parts[idx] || info.text;
  }}
  subtitles.classList.add('show');
}}

function loadAudioFor(n) {{
  audio.src = AUDIO_DATA[String(n)] || '';
  audio.playbackRate = parseFloat(speedSel.value);
  audioProgress.style.width = '0%';
}}

function showSlide(n, keepPlaying = false) {{
  current = Math.max(1, Math.min(total, n));
  slides.forEach(el => el.classList.toggle('active', Number(el.dataset.slide) === current));
  slideStatus.textContent = `${{current}} / ${{total}}`;
  scriptText.textContent = (SCRIPTS[String(current)] || {{}}).text || '';
  const wasPlaying = keepPlaying || !audio.paused;
  audio.pause();
  loadAudioFor(current);
  updateSubtitle();
  if (wasPlaying && keepPlaying) {{
    audio.play().catch(() => {{}});
    playBtn.textContent = '⏸ Pausar [P]';
  }} else {{
    playBtn.textContent = '▶ Narrar [P]';
  }}
  playSfx('slide');
}}

function togglePlay() {{
  if (!audio.src) loadAudioFor(current);
  if (audio.paused) {{
    audio.playbackRate = parseFloat(speedSel.value);
    audio.play().catch(() => {{}});
    playBtn.textContent = '⏸ Pausar [P]';
  }} else {{
    audio.pause();
    playBtn.textContent = '▶ Narrar [P]';
  }}
}}

audio.addEventListener('timeupdate', () => {{
  if (audio.duration) {{
    audioProgress.style.width = `${{(audio.currentTime / audio.duration) * 100}}%`;
  }}
  updateSubtitle();
}});
audio.addEventListener('ended', () => {{
  audioProgress.style.width = '100%';
  if (autoAdvance && current < total) {{
    showSlide(current + 1, true);
  }} else {{
    playBtn.textContent = '▶ Narrar [P]';
  }}
}});

document.getElementById('prevBtn').onclick = () => showSlide(current - 1);
document.getElementById('nextBtn').onclick = () => showSlide(current + 1);
playBtn.onclick = togglePlay;
speedSel.onchange = () => {{ audio.playbackRate = parseFloat(speedSel.value); }};
autoBtn.onclick = () => {{
  autoAdvance = !autoAdvance;
  autoBtn.classList.toggle('active', autoAdvance);
  autoBtn.textContent = autoAdvance ? 'Auto ✓' : 'Auto';
  playSfx('click');
}};
subBtn.onclick = () => {{
  subsOn = !subsOn;
  subBtn.classList.toggle('active', subsOn);
  updateSubtitle();
  playSfx('click');
}};
scriptBtn.onclick = () => {{
  scriptPanel.classList.toggle('show');
  scriptBtn.classList.toggle('active', scriptPanel.classList.contains('show'));
  playSfx('click');
}};
document.getElementById('closeScript').onclick = () => {{
  scriptPanel.classList.remove('show');
  scriptBtn.classList.remove('active');
}};
menuBtn.onclick = () => {{ menuModal.classList.add('show'); playSfx('click'); }};
document.getElementById('menuClose').onclick = () => menuModal.classList.remove('show');
sfxBtn.onclick = () => {{
  sfxOn = !sfxOn;
  sfxBtn.textContent = sfxOn ? 'SFX: ON' : 'SFX: OFF';
  sfxBtn.classList.toggle('active', !sfxOn);
}};

document.querySelectorAll('.menu-item').forEach(btn => {{
  btn.onclick = () => {{
    menuModal.classList.remove('show');
    showSlide(Number(btn.dataset.go));
  }};
}});

document.querySelectorAll('[data-dd]').forEach(btn => {{
  btn.onclick = () => {{
    const d = DRILLDOWNS[btn.dataset.dd];
    if (!d) return;
    document.getElementById('ddTag').textContent = d.tag;
    document.getElementById('ddTitle').textContent = d.title;
    document.getElementById('ddBody').textContent = d.body;
    document.getElementById('ddTip').textContent = d.tip;
    ddModal.classList.add('show');
    playSfx('click');
  }};
}});
document.getElementById('ddClose').onclick = () => ddModal.classList.remove('show');
[ddModal, menuModal].forEach(m => m.addEventListener('click', (e) => {{ if (e.target === m) m.classList.remove('show'); }}));

document.querySelectorAll('.q-opt').forEach(btn => {{
  btn.onclick = () => {{
    const qi = Number(btn.dataset.q);
    const oi = Number(btn.dataset.o);
    if (answered.has(qi)) return;
    answered.add(qi);
    const meta = QUIZ_META[qi];
    const group = document.querySelectorAll(`.q-opt[data-q="${{qi}}"]`);
    group.forEach(b => {{
      b.disabled = true;
      if (Number(b.dataset.o) === meta.correct) b.classList.add('correct');
    }});
    const fb = document.getElementById(`qfb-${{qi}}`);
    if (oi === meta.correct) {{
      score++;
      fb.textContent = meta.why;
      playSfx('ok');
    }} else {{
      btn.classList.add('wrong');
      fb.textContent = meta.why;
      playSfx('bad');
    }}
    document.getElementById('quizScore').textContent = `Puntaje: ${{score}} / ${{QUIZ_META.length}}`;
  }};
}});

document.addEventListener('keydown', (e) => {{
  if (e.key === 'ArrowRight' || e.key === ' ') {{ e.preventDefault(); showSlide(current + 1); }}
  else if (e.key === 'ArrowLeft') {{ e.preventDefault(); showSlide(current - 1); }}
  else if (e.key.toLowerCase() === 'p') {{ togglePlay(); }}
  else if (e.key.toLowerCase() === 's') {{ subBtn.click(); }}
  else if (e.key.toLowerCase() === 'g') {{ scriptBtn.click(); }}
  else if (e.key.toLowerCase() === 'm') {{ menuModal.classList.toggle('show'); }}
  else if (e.key === 'Escape') {{
    ddModal.classList.remove('show');
    menuModal.classList.remove('show');
    scriptPanel.classList.remove('show');
    scriptBtn.classList.remove('active');
  }}
}});

scriptText.textContent = SCRIPTS['1'].text;
loadAudioFor(1);
</script>
</body>
</html>
"""


def main():
    print("Sintetizando narración (edge-tts)...")
    audio_map = asyncio.run(synthesize_all())
    print("Optimizando logos institucionales EDUC·AI...")
    logo_uri = image_to_data_uri(LOGO_BANNER_SRC, max_dim=1100, quality=82)
    social_uri = image_to_data_uri(SOCIAL_BANNER_SRC, max_dim=900, quality=80)
    html = build_html(audio_map, logo_uri, social_uri)
    OUT_HTML.write_text(html, encoding="utf-8")
    mb = OUT_HTML.stat().st_size / (1024 * 1024)
    print(f"Generado: {OUT_HTML} ({mb:.2f} MB) con {len(SLIDES)} diapositivas.")


if __name__ == "__main__":
    main()
