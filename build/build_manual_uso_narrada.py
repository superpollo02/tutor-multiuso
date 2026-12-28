import asyncio
import base64
import json
from pathlib import Path
import edge_tts

VOICE = "es-AR-ElenaNeural"
OUT_HTML = Path("presentacion-manual-uso-narrada.html")
CACHE_DIR = Path("build/audio_cache/manual_uso")
CACHE_DIR.mkdir(parents=True, exist_ok=True)

SLIDES = [
    {
        "id": 1,
        "badge": "01 · PORTADA",
        "title": "Manual de Uso: Tutor Multiuso",
        "subtitle": "Guía práctica para crear presentaciones narradas y libros interactivos sin conocimientos técnicos",
        "narration": "Bienvenidos al Manual de Uso de Tutor Multiuso. En doce diapositivas vas a descubrir cómo funciona este entorno para crear presentaciones narradas, módulos educativos y libros interactivos, sin necesidad de saber programar ni usar la terminal.",
        "cards": [
            ("Sin Barreras", "Flujo guiado en lenguaje cotidiano con opciones recomendadas.", "El agente local tutor-maquetador te hace preguntas simples una por una y se encarga de todo el trabajo técnico."),
            ("100% Offline", "Archivos HTML únicos que funcionan sin internet ni servidores.", "Ideales para abrir con doble clic en cualquier navegador o subir directamente a aulas virtuales como Moodle."),
            ("Voz y Accesibilidad", "Narración neuronal embebida, subtítulos y guión sincronizado.", "Incluye control de velocidad, auto-avance, índice visual rápido y soporte para imprimir a PDF."),
        ],
    },
    {
        "id": 2,
        "badge": "02 · QUÉ PODÉS CREAR",
        "title": "Tres Caminos Posibles",
        "subtitle": "Elegí el formato que mejor se adapte a tu necesidad docente",
        "narration": "Al iniciar, podés elegir entre tres caminos claros: crear una presentación narrada con voz en off, diseñar un módulo educativo bajo la metodología Kit Aula Nueva, o armar un libro interactivo estilo Teach Me Everything.",
        "cards": [
            ("Presentación Narrada", "Diapositivas 16:9 con voz en off, subtítulos y drilldown.", "Ideal para explicar temas complejos en 5 a 10 minutos con apoyo visual y auditivo."),
            ("Módulo Kit Aula Nueva", "Estructura tripartita: Clase, Lectura y Práctica.", "Pensado para aulas virtuales en Moodle con criterios pedagógicos consistentes."),
            ("Libro Interactivo", "Tres niveles de lectura: Simple, Detallado y ELI5.", "Incluye cuestionarios por capítulo, tarjetas de repaso y simulaciones."),
        ],
    },
    {
        "id": 3,
        "badge": "03 · FLUJO GUIADO (I)",
        "title": "Primeras Decisiones: Qué y Para Quién",
        "subtitle": "El asistente te guía con preguntas concretas, una a la vez",
        "narration": "No tenés que adivinar qué pedir. El asistente te pregunta primero qué tipo de material querés, a qué público está dirigido, qué tono preferís y cuántas diapositivas necesitás, siempre marcando una opción recomendada.",
        "cards": [
            ("1. Tipo y Densidad", "Modo orador (ideas clave) vs. modo lectura (más detalle).", "En modo orador la pantalla queda limpia y la explicación profunda va en la voz."),
            ("2. Público y Tono", "Universitario, nivel medio o capacitación inicial.", "Adapta el vocabulario, los ejemplos y el nivel de formalidad automáticamente."),
            ("3. Extensión", "5–6 slides (resumen), 8–10 (estándar) o 12+ (detallado).", "Cada diapositiva dura entre 30 y 45 segundos de narración clara."),
        ],
    },
    {
        "id": 4,
        "badge": "04 · FLUJO GUIADO (II)",
        "title": "Voz, Estilo Gráfico y Animaciones",
        "subtitle": "Personalización visual y auditiva sin tocar código",
        "narration": "Luego elegís la voz narradora entre opciones rioplatenses o neutras, seleccionás uno de los seis estilos gráficos disponibles, y definís el nivel de animaciones para cuidar la vista del lector.",
        "cards": [
            ("4. Voz Neuronal", "Elena (AR), Tomás (AR) o Dalia (MX) con caché local.", "Los audios se guardan en build/audio_cache/ para regenerar rápido."),
            ("5. Seis Estilos Gráficos", "Midnight Tech, Academic Paper, Pizarra, Clean Slate, Vibrante y Blueprint.", "Cada estilo define paleta, contraste y tipografía coherente."),
            ("6. Animaciones Suaves", "Revelado progresivo para reducir la fatiga visual.", "Dosifica la lectura tarjeta por tarjeta y respeta prefers-reduced-motion."),
        ],
    },
    {
        "id": 5,
        "badge": "05 · FLUJO GUIADO (III)",
        "title": "Drilldown, Interactividad y Destino",
        "subtitle": "Profundización clicable y entrega lista para usar",
        "narration": "Por último, definís si querés tarjetas clicables para ampliar detalles sin recargar la pantalla, qué controles de subtítulos y sonidos incluir, y si el destino final es navegador, PDF o paquete SCORM para Moodle.",
        "cards": [
            ("7. Drilldown Clicable", "Hacé clic en cualquier tarjeta para ver el detalle extra.", "Mantiene la diapositiva limpia a primera vista y permite explorar a demanda."),
            ("8. Subtítulos y Sonidos", "Subtítulos (S), Guión (G), Índice (M) y sonidos sutiles.", "Podés activar efectos de sonido suaves al avanzar de diapositiva."),
            ("9. Destino de Uso", "HTML único, logo/colores propios o SCORM 1.2.", "Listo para abrir con doble clic o subir directo al aula virtual."),
        ],
    },
    {
        "id": 6,
        "badge": "06 · ATAJOS DE TECLADO",
        "title": "Control Total Desde el Teclado",
        "subtitle": "Navegación rápida durante una clase o estudio autónomo",
        "narration": "Todas las presentaciones narradas comparten los mismos atajos de teclado. Con las flechas cambiás de diapositiva, con la P reproducís o pausás, con la S activás subtítulos, con la G abrís el guión y con la M el índice visual.",
        "cards": [
            ("← / → y Espacio", "Avanzar o retroceder entre diapositivas.", "También podés usar los botones de la barra inferior."),
            ("P · S · G", "Pausar/Reproducir (P), Subtítulos (S) y Guión (G).", "El panel de guión permite leer todo el texto de la diapositiva actual."),
            ("M · Esc · Ctrl+P", "Índice visual (M), cerrar paneles (Esc) e imprimir a PDF.", "Al imprimir, las barras de control se ocultan automáticamente."),
        ],
    },
    {
        "id": 7,
        "badge": "07 · CONFIGURACIÓN LOCAL",
        "title": "Agentes y Habilidades en .agents/",
        "subtitle": "Personalización propia del proyecto con prioridad sobre la global",
        "narration": "El proyecto cuenta con su propia carpeta punto agents. Allí viven el agente local tutor-maquetador, la regla de flujo accesible y las habilidades locales de presentaciones narradas y Kit Aula Nueva.",
        "cards": [
            ("tutor-maquetador.md", "Agente especialista en .agents/agents/.", "Orquesta las 9 preguntas guiadas y ejecuta los scripts sin pedir comandos."),
            ("flujo-accesible.md", "Regla always_on en .agents/rules/.", "Garantiza lenguaje simple, defaults inteligentes y entrega lista para usar."),
            ("Skills Locales", "narrated-html-slides y kit-aula-nueva en .agents/skills/.", "Tienen prioridad 1 por sobre cualquier configuración global."),
        ],
    },
    {
        "id": 8,
        "badge": "08 · PRESENTACIONES DEL REPO",
        "title": "Catálogo Actual de Presentaciones",
        "subtitle": "Ejemplos listos para abrir y usar como referencia",
        "narration": "En la raíz del repositorio ya tenés presentaciones listas para probar: la Estructura Tripartita en versiones Aula, Video y Narrada, el Instructivo del Maquetador, y la presentación de Ingeniería de Prompts para la Práctica Docente.",
        "cards": [
            ("Estructura Tripartita", "Versiones -aula.html, -video.html y -narrada.html.", "Incluye simuladores en vivo, trivia y checklist en localStorage."),
            ("Instructivo Maquetador", "9 diapositivas en paleta Azul Noche Profundo.", "Explica la arquitectura Zero-CDN y el control de calidad offline."),
            ("Prompts Docente", "12 diapositivas con marco PTCF, Few-shot e hiperparámetros.", "Generada íntegramente con el flujo guiado del proyecto."),
        ],
    },
    {
        "id": 9,
        "badge": "09 · LIBROS INTERACTIVOS",
        "title": "Libros Estilo Teach Me Everything",
        "subtitle": "Estudio autónomo con tres niveles de profundidad",
        "narration": "Además de presentaciones, el proyecto incluye libros interactivos como Hebreo desde cero Volumen 1. Cada capítulo ofrece explicación simple, detallada y para principiantes, junto con cuestionarios y tarjetas de repaso.",
        "cards": [
            ("Tres Niveles", "Simple, Detallado y ELI5 en cada tema.", "El estudiante elige la profundidad según su avance."),
            ("Práctica Activa", "Cuestionarios con feedback y tarjetas de repaso.", "Explica por qué cada opción incorrecta está mal."),
            ("Regeneración Rápida", "python libros/hebreo-vol1/gen.py.", "Actualiza book.json y los 10 archivos de topics/*.json."),
        ],
    },
    {
        "id": 10,
        "badge": "10 · MANTENIMIENTO TÉCNICO",
        "title": "Comandos de Generación (build/)",
        "subtitle": "Para quienes deseen regenerar archivos desde la terminal",
        "narration": "Si sos usuario técnico o querés regenerar una presentación tras editar su guión, los scripts viven en la carpeta build. Recordá que en Windows PowerShell cinco punto uno se encadenan comandos con punto y coma.",
        "cards": [
            ("Tripartita", "node build/build-presentations.js", "Genera las versiones Aula y Video sincronizadas."),
            ("Narrada", "python build/generate_narration.py; node build/build-narrated.js", "Sintetiza MP3 y los embebe en Base64."),
            ("Prompts y Manual", "python build/build_prompts_docente_narrada.py", "Usa caché de audio para compilar en segundos."),
        ],
    },
    {
        "id": 11,
        "badge": "11 · REGLAS DE CALIDAD",
        "title": "Estándar Zero-CDN y Offline",
        "subtitle": "Por qué todo vive dentro de un único archivo HTML",
        "narration": "La regla más importante del proyecto es Zero-CDN: ningún archivo destinado a Moodle o uso offline debe enlazar fuentes, estilos o scripts externos. Todo el CSS, JavaScript y audio Base64 va embebido.",
        "cards": [
            ("Cero Enlaces Externos", "Sin Google Fonts, Bootstrap remoto ni CDN.", "Garantiza que funcione sin internet y sin bloqueos de firewall."),
            ("Escala Fija 16:9", "1920 × 1080 px escalado automáticamente al viewport.", "Mantiene el diseño intacto en proyectores, PC y celulares."),
            ("Caché Inteligente", "Audios guardados en build/audio_cache/.", "Evita volver a sintetizar locuciones que no cambiaron."),
        ],
    },
    {
        "id": 12,
        "badge": "12 · CIERRE",
        "title": "Listo para Empezar",
        "subtitle": "Abrí tu tema o material y dejá que el asistente te guíe",
        "narration": "Ya conocés todo el potencial de Tutor Multiuso. Para empezar, simplemente decile al asistente qué tema querés enseñar o adjuntá tu documento fuente. ¡Éxitos con tus próximas presentaciones y aulas virtuales!",
        "cards": [
            ("Paso 1", "Traé tu tema, apuntes o documento fuente.", "No hace falta formatearlo previamente."),
            ("Paso 2", "Respondé las preguntas guiadas a tu ritmo.", "Siempre tenés una opción recomendada lista para elegir."),
            ("Paso 3", "Abrí tu HTML con doble clic y compartilo.", "Funciona en cualquier navegador, sin instalar nada."),
        ],
    },
]


async def synth_all():
    audio_map = {}
    for s in SLIDES:
        mp3_path = CACHE_DIR / f"slide_{s['id']:02d}.mp3"
        if not mp3_path.exists():
            comm = edge_tts.Communicate(s["narration"], VOICE)
            await comm.save(str(mp3_path))
        b64 = base64.b64encode(mp3_path.read_bytes()).decode("ascii")
        audio_map[s["id"]] = f"data:audio/mpeg;base64,{b64}"
    return audio_map


def build_html(audio_map):
    sections_html = []
    index_items = []
    for idx, s in enumerate(SLIDES):
        cards_html = "\n".join(
            f'''        <div class="card" style="--d:{i * 90}ms" data-title="{title}" data-detail="{detail}">
          <div class="card-top">
            <h3>{title}</h3>
            <span class="drill-hint">+ Ver más</span>
          </div>
          <p>{desc}</p>
        </div>'''
            for i, (title, desc, detail) in enumerate(s["cards"])
        )
        active_cls = " active" if idx == 0 else ""
        sections_html.append(f'''    <section class="slide{active_cls}" data-index="{idx}" data-id="{s['id']}">
      <div class="slide-inner">
        <div class="badge">{s['badge']}</div>
        <h1>{s['title']}</h1>
        <p class="subtitle">{s['subtitle']}</p>
        <div class="cards-grid">
{cards_html}
        </div>
      </div>
    </section>''')
        index_items.append(f'<button class="idx-item" data-jump="{idx}"><span>{s["id"]:02d}</span> {s["title"]}</button>')

    slides_json = json.dumps(
        [{"id": s["id"], "title": s["title"], "narration": s["narration"], "audio": audio_map[s["id"]]} for s in SLIDES],
        ensure_ascii=False,
    )

    html = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Manual de Uso: Tutor Multiuso — Presentación Narrada</title>
<style>
  :root {{
    --bg: #13251c;
    --bg-deep: #0b1610;
    --surface: #1b3327;
    --surface-2: #244233;
    --chalk: #f8fafc;
    --muted: #cbd5e1;
    --marker: #fde047;
    --cyan: #67e8f9;
    --border: rgba(248, 250, 252, 0.22);
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 100%; height: 100%;
    background: var(--bg-deep);
    color: var(--chalk);
    font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
    overflow: hidden;
  }}
  .viewport {{
    width: 100vw; height: 100vh;
    display: flex; align-items: center; justify-content: center;
  }}
  .stage {{
    width: 1920px; height: 1080px;
    background: radial-gradient(circle at 20% 20%, #1d382a 0%, var(--bg) 65%, #0f1e16 100%);
    position: relative;
    transform-origin: center center;
    box-shadow: 0 25px 80px rgba(0, 0, 0, 0.7);
    overflow: hidden;
    border: 2px solid var(--border);
  }}
  .slide {{
    position: absolute; inset: 0;
    padding: 90px 120px 150px 120px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    opacity: 0;
    visibility: hidden;
    pointer-events: none;
    transition: opacity 0.35s ease;
  }}
  .slide.active {{
    opacity: 1;
    visibility: visible;
    pointer-events: auto;
  }}
  .badge {{
    display: inline-block;
    align-self: flex-start;
    padding: 10px 22px;
    border-radius: 999px;
    background: rgba(253, 224, 71, 0.14);
    border: 1px solid rgba(253, 224, 71, 0.5);
    color: var(--marker);
    font-size: 22px;
    font-weight: 700;
    letter-spacing: 0.08em;
    margin-bottom: 24px;
  }}
  h1 {{
    font-size: 70px;
    line-height: 1.1;
    font-weight: 800;
    margin-bottom: 20px;
    color: var(--chalk);
  }}
  .subtitle {{
    font-size: 33px;
    line-height: 1.38;
    color: var(--muted);
    max-width: 1420px;
    margin-bottom: 52px;
  }}
  .cards-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 32px;
  }}
  .card {{
    background: var(--surface);
    border: 1.5px solid var(--border);
    border-radius: 22px;
    padding: 34px 32px;
    cursor: pointer;
    transition: transform 0.2s ease, border-color 0.2s ease;
    opacity: 0;
    transform: translateY(14px);
  }}
  .slide.active .card {{
    animation: fadeUp 0.45s ease forwards;
    animation-delay: var(--d, 0ms);
  }}
  @keyframes fadeUp {{
    to {{ opacity: 1; transform: translateY(0); }}
  }}
  @media (prefers-reduced-motion: reduce) {{
    .slide {{ transition: none; }}
    .card {{ opacity: 1; transform: none; animation: none !important; }}
  }}
  .card:hover {{
    transform: translateY(-4px);
    border-color: var(--marker);
  }}
  .card-top {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 14px;
    gap: 12px;
  }}
  .card h3 {{
    font-size: 29px;
    color: var(--marker);
    font-weight: 700;
  }}
  .drill-hint {{
    font-size: 17px;
    color: var(--cyan);
    border: 1px solid rgba(103, 232, 249, 0.4);
    padding: 4px 10px;
    border-radius: 999px;
    white-space: nowrap;
  }}
  .card p {{
    font-size: 25px;
    line-height: 1.45;
    color: var(--chalk);
  }}
  .subtitles-bar {{
    position: absolute;
    left: 120px; right: 120px; bottom: 108px;
    background: rgba(11, 22, 16, 0.92);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 16px 26px;
    font-size: 24px;
    line-height: 1.4;
    color: var(--chalk);
    text-align: center;
    display: none;
  }}
  .subtitles-bar.visible {{ display: block; }}
  .controls {{
    position: absolute;
    left: 0; right: 0; bottom: 0;
    height: 88px;
    background: rgba(11, 22, 16, 0.94);
    border-top: 1px solid var(--border);
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 48px;
    font-size: 20px;
  }}
  .ctrl-group {{ display: flex; align-items: center; gap: 12px; }}
  button, select {{
    background: var(--surface-2);
    color: var(--chalk);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px 16px;
    font-size: 18px;
    cursor: pointer;
  }}
  button:hover {{ border-color: var(--marker); }}
  .counter {{ color: var(--muted); font-variant-numeric: tabular-nums; min-width: 86px; text-align: center; }}
  .drawer, .modal {{
    position: absolute;
    background: rgba(11, 22, 16, 0.97);
    border: 1px solid var(--border);
    z-index: 30;
    display: none;
  }}
  .drawer {{
    top: 0; right: 0; bottom: 88px;
    width: 520px;
    border-left: 1px solid var(--border);
    padding: 36px;
    overflow-y: auto;
  }}
  .drawer.open {{ display: block; }}
  .drawer h2 {{ font-size: 28px; margin-bottom: 16px; color: var(--marker); }}
  .drawer p {{ font-size: 22px; line-height: 1.55; color: var(--chalk); }}
  .modal {{
    inset: 140px 260px 180px 260px;
    border-radius: 24px;
    padding: 44px;
    box-shadow: 0 30px 90px rgba(0, 0, 0, 0.8);
    flex-direction: column;
    justify-content: space-between;
  }}
  .modal.open {{ display: flex; }}
  .modal h2 {{ font-size: 38px; color: var(--marker); margin-bottom: 18px; }}
  .modal p {{ font-size: 28px; line-height: 1.5; color: var(--chalk); }}
  .idx-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
    margin-top: 20px;
  }}
  .idx-item {{
    text-align: left;
    padding: 14px 18px;
    font-size: 19px;
  }}
  .idx-item span {{ color: var(--marker); font-weight: 700; margin-right: 8px; }}
  @media print {{
    .controls, .drawer, .modal, .subtitles-bar {{ display: none !important; }}
    .stage {{ transform: none !important; width: 100%; height: auto; box-shadow: none; border: none; }}
    .slide {{ opacity: 1 !important; visibility: visible !important; position: relative; page-break-after: always; min-height: 100vh; }}
    .card {{ opacity: 1 !important; transform: none !important; }}
  }}
</style>
</head>
<body>
<div class="viewport">
  <div class="stage" id="stage">
{chr(10).join(sections_html)}

    <div class="subtitles-bar" id="subtitlesBar"></div>

    <aside class="drawer" id="scriptDrawer">
      <h2>Guión de la diapositiva</h2>
      <p id="scriptText"></p>
    </aside>

    <div class="modal" id="drillModal">
      <div>
        <h2 id="drillTitle"></h2>
        <p id="drillBody"></p>
      </div>
      <div style="display:flex;justify-content:flex-end;">
        <button id="closeDrill">Cerrar (Esc)</button>
      </div>
    </div>

    <div class="modal" id="indexModal">
      <div>
        <h2>Índice Rápido</h2>
        <div class="idx-grid">
          {''.join(index_items)}
        </div>
      </div>
      <div style="display:flex;justify-content:flex-end;margin-top:20px;">
        <button id="closeIndex">Cerrar (Esc)</button>
      </div>
    </div>

    <footer class="controls">
      <div class="ctrl-group">
        <button id="prevBtn" title="Anterior (←)">◀ Anterior</button>
        <span class="counter" id="counter">1 / {len(SLIDES)}</span>
        <button id="nextBtn" title="Siguiente (→)">Siguiente ▶</button>
      </div>
      <div class="ctrl-group">
        <button id="playBtn" title="Reproducir / Pausar (P)">▶ Reproducir</button>
        <select id="rateSelect" title="Velocidad">
          <option value="0.9">0.9x</option>
          <option value="1.0" selected>1.0x</option>
          <option value="1.15">1.15x</option>
          <option value="1.25">1.25x</option>
        </select>
        <label style="display:flex;align-items:center;gap:8px;cursor:pointer;">
          <input type="checkbox" id="autoAdvance" checked /> Auto-avance
        </label>
        <label style="display:flex;align-items:center;gap:8px;cursor:pointer;">
          <input type="checkbox" id="sfxToggle" checked /> Sonidos
        </label>
      </div>
      <div class="ctrl-group">
        <button id="indexBtn" title="Índice (M)">Índice (M)</button>
        <button id="subsBtn" title="Subtítulos (S)">Subtítulos (S)</button>
        <button id="scriptBtn" title="Guión (G)">Guión (G)</button>
      </div>
    </footer>
  </div>
</div>

<script>
  const SLIDES_DATA = {slides_json};
  const stage = document.getElementById("stage");
  const sections = Array.from(document.querySelectorAll(".slide"));
  const counterEl = document.getElementById("counter");
  const playBtn = document.getElementById("playBtn");
  const rateSelect = document.getElementById("rateSelect");
  const autoAdvance = document.getElementById("autoAdvance");
  const sfxToggle = document.getElementById("sfxToggle");
  const subsBar = document.getElementById("subtitlesBar");
  const scriptDrawer = document.getElementById("scriptDrawer");
  const scriptText = document.getElementById("scriptText");
  const drillModal = document.getElementById("drillModal");
  const drillTitle = document.getElementById("drillTitle");
  const drillBody = document.getElementById("drillBody");
  const indexModal = document.getElementById("indexModal");

  let current = 0;
  let audio = new Audio();
  let isPlaying = false;
  let audioCtx = null;

  function playSfx() {{
    if (!sfxToggle.checked) return;
    try {{
      audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = "sine";
      osc.frequency.setValueAtTime(520, audioCtx.currentTime);
      osc.frequency.exponentialRampToValueAtTime(660, audioCtx.currentTime + 0.08);
      gain.gain.setValueAtTime(0.04, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.09);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start();
      osc.stop(audioCtx.currentTime + 0.09);
    }} catch (e) {{}}
  }}

  function scaleStage() {{
    const scale = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
    stage.style.transform = `scale(${{scale}})`;
  }}
  window.addEventListener("resize", scaleStage);
  scaleStage();

  function renderSlide(idx, autoplay = false, withSfx = true) {{
    current = (idx + sections.length) % sections.length;
    sections.forEach((sec, i) => sec.classList.toggle("active", i === current));
    const data = SLIDES_DATA[current];
    counterEl.textContent = `${{current + 1}} / ${{sections.length}}`;
    subsBar.textContent = data.narration;
    scriptText.textContent = data.narration;
    if (withSfx) playSfx();
    audio.pause();
    audio.src = data.audio;
    audio.playbackRate = parseFloat(rateSelect.value);
    if (autoplay) {{
      playAudio();
    }} else {{
      isPlaying = false;
      playBtn.textContent = "▶ Reproducir";
    }}
  }}

  function playAudio() {{
    audio.playbackRate = parseFloat(rateSelect.value);
    audio.play().then(() => {{
      isPlaying = true;
      playBtn.textContent = "⏸ Pausar";
    }}).catch(() => {{
      isPlaying = false;
      playBtn.textContent = "▶ Reproducir";
    }});
  }}

  function togglePlay() {{
    if (isPlaying) {{
      audio.pause();
      isPlaying = false;
      playBtn.textContent = "▶ Reproducir";
    }} else {{
      playAudio();
    }}
  }}

  audio.addEventListener("ended", () => {{
    isPlaying = false;
    playBtn.textContent = "▶ Reproducir";
    if (autoAdvance.checked && current < sections.length - 1) {{
      renderSlide(current + 1, true);
    }}
  }});

  document.querySelectorAll(".card").forEach(card => {{
    card.addEventListener("click", () => {{
      drillTitle.textContent = card.dataset.title;
      drillBody.textContent = card.dataset.detail;
      drillModal.classList.add("open");
    }});
  }});

  document.querySelectorAll(".idx-item").forEach(btn => {{
    btn.addEventListener("click", () => {{
      indexModal.classList.remove("open");
      renderSlide(parseInt(btn.dataset.jump, 10), isPlaying);
    }});
  }});

  document.getElementById("prevBtn").onclick = () => renderSlide(current - 1, isPlaying);
  document.getElementById("nextBtn").onclick = () => renderSlide(current + 1, isPlaying);
  playBtn.onclick = togglePlay;
  rateSelect.onchange = () => {{ audio.playbackRate = parseFloat(rateSelect.value); }};
  document.getElementById("subsBtn").onclick = () => subsBar.classList.toggle("visible");
  document.getElementById("scriptBtn").onclick = () => scriptDrawer.classList.toggle("open");
  document.getElementById("indexBtn").onclick = () => indexModal.classList.toggle("open");
  document.getElementById("closeDrill").onclick = () => drillModal.classList.remove("open");
  document.getElementById("closeIndex").onclick = () => indexModal.classList.remove("open");

  window.addEventListener("keydown", (e) => {{
    if (e.key === "ArrowRight") renderSlide(current + 1, isPlaying);
    else if (e.key === "ArrowLeft") renderSlide(current - 1, isPlaying);
    else if (e.key.toLowerCase() === "p") togglePlay();
    else if (e.key.toLowerCase() === "s") subsBar.classList.toggle("visible");
    else if (e.key.toLowerCase() === "g") scriptDrawer.classList.toggle("open");
    else if (e.key.toLowerCase() === "m") indexModal.classList.toggle("open");
    else if (e.key === "Escape") {{
      scriptDrawer.classList.remove("open");
      drillModal.classList.remove("open");
      indexModal.classList.remove("open");
    }}
  }});

  renderSlide(0, false, false);
</script>
</body>
</html>'''
    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"Generado: {OUT_HTML} ({len(SLIDES)} diapositivas)")


if __name__ == "__main__":
    audios = asyncio.run(synth_all())
    build_html(audios)
