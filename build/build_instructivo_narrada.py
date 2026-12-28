import asyncio
import base64
import json
import os
from pathlib import Path
import edge_tts

VOICE = "es-AR-ElenaNeural"
OUT_HTML = Path("presentacion-instructivo-maquetador-narrada.html")
CACHE_DIR = Path("build/audio_cache/instructivo")
CACHE_DIR.mkdir(parents=True, exist_ok=True)

SLIDES = [
    {
        "id": 1,
        "badge": "01 · PORTADA",
        "title": "Maquetador HTML5 Offline",
        "subtitle": "Instructivo operativo para crear presentaciones 16:9 Zero-CDN con narración neuronal",
        "narration": "Bienvenidos al instructivo del Maquetador HTML5 Offline. En nueve diapositivas vamos a recorrer cómo diseñar, narrar y validar presentaciones dieciséis novenos listas para Moodle, sin depender de internet ni servidores externos.",
        "cards": [
            ("Formato", "1920 × 1080 px fijo con escala automática al viewport."),
            ("Cero Red", "100% Zero-CDN: fuentes, estilos, scripts y audios embebidos."),
            ("Voz Neural", "Pistas MP3 en Base64 con subtítulos y guión sincronizado."),
        ],
    },
    {
        "id": 2,
        "badge": "02 · ARQUITECTURA",
        "title": "Anatomía de un Archivo Único",
        "subtitle": "Todo vive dentro de un solo documento HTML autocontenido",
        "narration": "La regla de oro es la portabilidad total. Cada presentación es un único archivo HTML con estilos CSS inline, lógica JavaScript sin librerías externas y pistas de audio codificadas en Base64. Si funciona sin conexión, funciona en cualquier aula virtual.",
        "cards": [
            ("Semántica", "Cada diapositiva usa una etiqueta <section> independiente."),
            ("Sin CDN", "Prohibido enlazar Google Fonts, Bootstrap remoto o D3 externo."),
            ("Impresión", "Reglas @media print para exportar a PDF sin barras de control."),
        ],
    },
    {
        "id": 3,
        "badge": "03 · FLUJO DE TRABAJO",
        "title": "Tres Pasos de Producción",
        "subtitle": "De la fuente de contenido al paquete narrado",
        "narration": "El flujo se divide en tres etapas claras. Primero definimos la estructura y el guión de cada sección. Segundo sintetizamos la voz en off con Edge TTS. Tercero ensamblamos el HTML final y ejecutamos el control de calidad antes de publicar.",
        "cards": [
            ("1. Guión", "Texto claro, directo y segmentado por diapositiva."),
            ("2. Síntesis", "Generación de MP3 con es-AR-ElenaNeural o TomasNeural."),
            ("3. Ensamble", "Inyección de Base64, controles y verificación automática."),
        ],
    },
    {
        "id": 4,
        "badge": "04 · AUDIO NEURONAL",
        "title": "Voz en Off Embebida",
        "subtitle": "Sincronización determinista sin archivos sueltos",
        "narration": "Para evitar enlaces rotos al subir el material a Moodle, cada locución se convierte a Base64 y se asocia a su sección. El reproductor permite pausar, cambiar la velocidad entre cero punto nueve y uno punto veinticinco, y activar el avance automático.",
        "cards": [
            ("Paridad 1:1", "Misma cantidad de <section> que de pistas data:audio/mpeg;base64."),
            ("Velocidad", "Selector rápido: 0.9x, 1.0x, 1.15x y 1.25x."),
            ("Auto-avance", "Pasa a la siguiente diapositiva al finalizar el audio."),
        ],
    },
    {
        "id": 5,
        "badge": "05 · SUBTÍTULOS Y GUIÓN",
        "title": "Lectura Accesible en Vivo",
        "subtitle": "Doble soporte visual para estudio silencioso o con audio",
        "narration": "No todos los estudiantes escuchan con auriculares. Por eso la tecla S activa subtítulos en pantalla y la tecla G despliega el panel lateral con el guión completo, permitiendo leer o repasar a ritmo propio.",
        "cards": [
            ("Tecla S", "Muestra u oculta el zócalo de subtítulos en tiempo real."),
            ("Tecla G", "Abre el panel de guión para lectura o grabación."),
            ("Tecla P", "Inicia o pausa la narración de la diapositiva actual."),
        ],
    },
    {
        "id": 6,
        "badge": "06 · INTERACTIVIDAD",
        "title": "Navegación y Atajos",
        "subtitle": "Control total desde teclado o barra inferior",
        "narration": "La navegación responde tanto al clic como al teclado. Las flechas izquierda y derecha cambian de diapositiva, la tecla M abre el índice visual rápido y Escape cierra cualquier panel abierto.",
        "cards": [
            ("Flechas / Espacio", "Avanzar o retroceder entre las 9 diapositivas."),
            ("Tecla M", "Índice visual para saltar directo a cualquier tema."),
            ("Tecla Esc", "Cierra el índice o el panel de guión al instante."),
        ],
    },
    {
        "id": 7,
        "badge": "07 · ACCESIBILIDAD",
        "title": "Diseño Inclusivo y Movimiento",
        "subtitle": "Respeto por las preferencias del sistema operativo",
        "narration": "El diseño cuida el contraste tipográfico sobre fondo azul noche profundo y respeta la consulta de medios prefers-reduced-motion. Quien prefiera una interfaz sin transiciones recibe una experiencia estática y legible.",
        "cards": [
            ("Contraste", "Paleta oscura de alto contraste con acentos cian y ámbar."),
            ("Movimiento", "@media (prefers-reduced-motion: reduce) desactiva animaciones."),
            ("Foco visible", "Botones con estados :focus-visible claros para teclado."),
        ],
    },
    {
        "id": 8,
        "badge": "08 · CONTROL DE CALIDAD",
        "title": "Gate offline-html-qa",
        "subtitle": "Cuatro verificaciones obligatorias antes de entregar",
        "narration": "Antes de dar por terminada una presentación, ejecutamos la auditoría offline HTML QA. Verificamos cero enlaces externos, paridad exacta entre secciones y audios, sintaxis JavaScript limpia y soporte de atajos.",
        "cards": [
            ("Zero-CDN", "0 referencias http/https externas en scripts o estilos."),
            ("Paridad", "9 etiquetas <section> = 9 pistas Base64 embebidas."),
            ("Sintaxis JS", "Sin errores de consola al cargar en navegador."),
        ],
    },
    {
        "id": 9,
        "badge": "09 · PUBLICACIÓN",
        "title": "Moodle y Sincronización Git",
        "subtitle": "Entrega final y respaldo en repositorio",
        "narration": "Con la auditoría aprobada, el archivo HTML se sube directo a Moodle como recurso autónomo. En paralelo, registramos los cambios en GitHub usando el flujo seguro para PowerShell cinco punto uno. Listo para usar.",
        "cards": [
            ("Moodle", "Subir como Archivo HTML o paquete sin dependencias."),
            ("Git Sync", "Staging selectivo, commit claro y push a origin/main."),
            ("Resultado", "Material durable, rápido y 100% offline."),
        ],
    },
]


async def synth_all():
    audios = []
    for s in SLIDES:
        mp3_path = CACHE_DIR / f"s{s['id']}.mp3"
        if not mp3_path.exists():
            comm = edge_tts.Communicate(s["narration"], VOICE)
            await comm.save(str(mp3_path))
        b64 = base64.b64encode(mp3_path.read_bytes()).decode("ascii")
        audios.append(f"data:audio/mpeg;base64,{b64}")
    return audios


def build_html(audios):
    sections_html = []
    for idx, s in enumerate(SLIDES):
        active = " active" if idx == 0 else ""
        cards_html = "\n".join(
            f'<div class="card"><h3>{title}</h3><p>{desc}</p></div>'
            for title, desc in s["cards"]
        )
        sections_html.append(
            f"""<section class="slide{active}" data-index="{idx}">
  <div class="badge">{s['badge']}</div>
  <h1>{s['title']}</h1>
  <p class="subtitle">{s['subtitle']}</p>
  <div class="grid">{cards_html}</div>
</section>"""
        )

    slides_block = "\n".join(sections_html)
    scripts_json = json.dumps(
        [{"id": s["id"], "title": s["title"], "text": s["narration"]} for s in SLIDES],
        ensure_ascii=False,
    )
    audios_json = json.dumps(audios)

    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Instructivo del Maquetador HTML5 Offline</title>
<style>
  :root {{
    --bg: #070d1a;
    --surface: #0f1b33;
    --surface-2: #162647;
    --border: #253b6e;
    --text: #f1f5f9;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --amber: #fbbf24;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    background: #030712;
    color: var(--text);
    font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
    height: 100vh;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  #stage {{
    width: 1920px;
    height: 1080px;
    background: radial-gradient(circle at 85% 15%, #13254a 0%, var(--bg) 55%);
    position: relative;
    transform-origin: center center;
    overflow: hidden;
    border: 1px solid var(--border);
  }}
  section.slide {{
    position: absolute;
    inset: 0 0 88px 0;
    padding: 84px 110px;
    display: none;
    flex-direction: column;
    justify-content: center;
    gap: 28px;
  }}
  section.slide.active {{
    display: flex;
    animation: fadeIn 0.35s ease-out;
  }}
  @keyframes fadeIn {{
    from {{ opacity: 0; transform: translateY(10px); }}
    to {{ opacity: 1; transform: translateY(0); }}
  }}
  @media (prefers-reduced-motion: reduce) {{
    section.slide.active {{ animation: none; }}
  }}
  .badge {{
    display: inline-block;
    align-self: flex-start;
    padding: 8px 18px;
    border-radius: 999px;
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.4);
    color: var(--accent);
    font-size: 20px;
    font-weight: 700;
    letter-spacing: 0.08em;
  }}
  h1 {{
    font-size: 72px;
    line-height: 1.08;
    font-weight: 800;
    letter-spacing: -0.02em;
  }}
  .subtitle {{
    font-size: 30px;
    color: var(--muted);
    max-width: 1200px;
    line-height: 1.4;
  }}
  .grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 28px;
    margin-top: 24px;
  }}
  .card {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 36px;
    display: flex;
    flex-direction: column;
    gap: 14px;
  }}
  .card h3 {{
    font-size: 28px;
    color: var(--amber);
  }}
  .card p {{
    font-size: 24px;
    line-height: 1.45;
    color: var(--text);
  }}
  #subtitle-box {{
    position: absolute;
    left: 110px;
    right: 110px;
    bottom: 108px;
    background: rgba(3, 7, 18, 0.88);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 18px 28px;
    font-size: 26px;
    line-height: 1.4;
    text-align: center;
    display: none;
  }}
  #subtitle-box.visible {{ display: block; }}
  #bar {{
    position: absolute;
    left: 0;
    right: 0;
    bottom: 0;
    height: 88px;
    background: rgba(15, 27, 51, 0.96);
    border-top: 1px solid var(--border);
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 0 36px;
  }}
  button {{
    background: var(--surface-2);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px 18px;
    font-size: 20px;
    cursor: pointer;
  }}
  button:hover {{ border-color: var(--accent); }}
  button:focus-visible {{ outline: 3px solid var(--accent); outline-offset: 2px; }}
  button.on {{ background: rgba(56, 189, 248, 0.22); border-color: var(--accent); color: var(--accent); }}
  #progress-wrap {{
    flex: 1;
    height: 10px;
    background: #091122;
    border-radius: 999px;
    overflow: hidden;
  }}
  #progress-fill {{
    height: 100%;
    width: 0%;
    background: var(--accent);
  }}
  #counter {{ font-size: 20px; color: var(--muted); min-width: 72px; text-align: center; }}
  #script-panel, #index-modal {{
    position: absolute;
    background: rgba(7, 13, 26, 0.97);
    border: 1px solid var(--border);
    display: none;
    z-index: 20;
  }}
  #script-panel.open {{
    display: flex;
    flex-direction: column;
    top: 24px;
    right: 24px;
    bottom: 104px;
    width: 520px;
    border-radius: 18px;
    padding: 28px;
    gap: 16px;
  }}
  #script-panel h2, #index-modal h2 {{ font-size: 28px; color: var(--accent); }}
  #script-body {{ font-size: 24px; line-height: 1.55; color: var(--text); overflow-y: auto; }}
  #index-modal.open {{
    display: flex;
    flex-direction: column;
    inset: 60px 140px 120px 140px;
    border-radius: 22px;
    padding: 36px;
    gap: 20px;
  }}
  #index-list {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    overflow-y: auto;
  }}
  .idx-item {{
    text-align: left;
    padding: 20px;
    font-size: 22px;
  }}
  @media print {{
    body {{ background: #fff; height: auto; overflow: visible; display: block; }}
    #stage {{ transform: none !important; width: 1920px; height: auto; border: none; }}
    section.slide {{ position: relative; display: flex !important; page-break-after: always; height: 1080px; }}
    #bar, #subtitle-box, #script-panel, #index-modal {{ display: none !important; }}
  }}
</style>
</head>
<body>
<div id="stage">
  {slides_block}
  <div id="subtitle-box"></div>
  <div id="script-panel">
    <h2>Guión de locución</h2>
    <div id="script-body"></div>
  </div>
  <div id="index-modal">
    <h2>Índice de diapositivas</h2>
    <div id="index-list"></div>
  </div>
  <div id="bar">
    <button id="btn-prev" title="Anterior (←)">◀</button>
    <span id="counter">1 / 9</span>
    <button id="btn-next" title="Siguiente (→)">▶</button>
    <button id="btn-play" title="Narrar (P)">▶ Narrar [P]</button>
    <div id="progress-wrap"><div id="progress-fill"></div></div>
    <button id="btn-speed" title="Velocidad">1.0x</button>
    <button id="btn-auto" class="on" title="Auto-avance">Auto ✓</button>
    <button id="btn-sub" title="Subtítulos (S)">Subtítulos [S]</button>
    <button id="btn-script" title="Guión (G)">Guión [G]</button>
    <button id="btn-index" title="Índice (M)">Índice [M]</button>
  </div>
</div>
<script>
const AUDIOS = {audios_json};
const SCRIPTS = {scripts_json};
const SPEEDS = [0.9, 1.0, 1.15, 1.25];
let current = 0;
let speedIdx = 1;
let autoAdvance = true;
let showSub = false;
const audio = new Audio();

const stage = document.getElementById('stage');
const slides = Array.from(document.querySelectorAll('section.slide'));
const counter = document.getElementById('counter');
const fill = document.getElementById('progress-fill');
const subBox = document.getElementById('subtitle-box');
const scriptPanel = document.getElementById('script-panel');
const scriptBody = document.getElementById('script-body');
const indexModal = document.getElementById('index-modal');
const indexList = document.getElementById('index-list');
const btnPlay = document.getElementById('btn-play');
const btnSpeed = document.getElementById('btn-speed');
const btnAuto = document.getElementById('btn-auto');
const btnSub = document.getElementById('btn-sub');
const btnScript = document.getElementById('btn-script');

function fitStage() {{
  const s = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
  stage.style.transform = 'scale(' + s + ')';
}}
window.addEventListener('resize', fitStage);
fitStage();

SCRIPTS.forEach((item, i) => {{
  const b = document.createElement('button');
  b.className = 'idx-item';
  b.textContent = item.id + '. ' + item.title;
  b.onclick = () => {{ goTo(i); indexModal.classList.remove('open'); }};
  indexList.appendChild(b);
}});

function updateUI() {{
  slides.forEach((el, i) => el.classList.toggle('active', i === current));
  counter.textContent = (current + 1) + ' / ' + slides.length;
  scriptBody.textContent = SCRIPTS[current].text;
  subBox.textContent = SCRIPTS[current].text;
  subBox.classList.toggle('visible', showSub);
  fill.style.width = '0%';
}}

function goTo(idx, keepPlaying = false) {{
  current = (idx + slides.length) % slides.length;
  audio.pause();
  audio.src = AUDIOS[current];
  audio.playbackRate = SPEEDS[speedIdx];
  updateUI();
  if (keepPlaying) {{
    audio.play().catch(() => {{}});
    btnPlay.textContent = '⏸ Pausar [P]';
  }} else {{
    btnPlay.textContent = '▶ Narrar [P]';
  }}
}}

function togglePlay() {{
  if (!audio.src) audio.src = AUDIOS[current];
  audio.playbackRate = SPEEDS[speedIdx];
  if (audio.paused) {{
    audio.play().catch(() => {{}});
    btnPlay.textContent = '⏸ Pausar [P]';
  }} else {{
    audio.pause();
    btnPlay.textContent = '▶ Narrar [P]';
  }}
}}

audio.addEventListener('timeupdate', () => {{
  if (audio.duration) fill.style.width = (audio.currentTime / audio.duration * 100) + '%';
}});
audio.addEventListener('ended', () => {{
  if (autoAdvance && current < slides.length - 1) goTo(current + 1, true);
  else btnPlay.textContent = '▶ Narrar [P]';
}});

document.getElementById('btn-prev').onclick = () => goTo(current - 1);
document.getElementById('btn-next').onclick = () => goTo(current + 1);
btnPlay.onclick = togglePlay;
btnSpeed.onclick = () => {{
  speedIdx = (speedIdx + 1) % SPEEDS.length;
  btnSpeed.textContent = SPEEDS[speedIdx] + 'x';
  audio.playbackRate = SPEEDS[speedIdx];
}};
btnAuto.onclick = () => {{
  autoAdvance = !autoAdvance;
  btnAuto.classList.toggle('on', autoAdvance);
  btnAuto.textContent = autoAdvance ? 'Auto ✓' : 'Auto ✕';
}};
btnSub.onclick = () => {{
  showSub = !showSub;
  btnSub.classList.toggle('on', showSub);
  subBox.classList.toggle('visible', showSub);
}};
btnScript.onclick = () => {{
  scriptPanel.classList.toggle('open');
  btnScript.classList.toggle('on', scriptPanel.classList.contains('open'));
}};
document.getElementById('btn-index').onclick = () => indexModal.classList.toggle('open');

document.addEventListener('keydown', (e) => {{
  if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {{ e.preventDefault(); goTo(current + 1); }}
  else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {{ e.preventDefault(); goTo(current - 1); }}
  else if (e.key.toLowerCase() === 'p') togglePlay();
  else if (e.key.toLowerCase() === 's') btnSub.click();
  else if (e.key.toLowerCase() === 'g') btnScript.click();
  else if (e.key.toLowerCase() === 'm') indexModal.classList.toggle('open');
  else if (e.key === 'Escape') {{ scriptPanel.classList.remove('open'); indexModal.classList.remove('open'); btnScript.classList.remove('on'); }}
}});

goTo(0);
</script>
</body>
</html>
"""
    tmp = OUT_HTML.with_suffix(".html.tmp")
    tmp.write_text(html, encoding="utf-8")
    os.replace(tmp, OUT_HTML)
    print(f"Generated {OUT_HTML} ({len(html)} bytes)")


if __name__ == "__main__":
    audios = asyncio.run(synth_all())
    build_html(audios)
