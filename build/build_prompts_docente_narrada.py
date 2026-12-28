import asyncio
import base64
import json
from pathlib import Path
import edge_tts

VOICE = "es-AR-ElenaNeural"
OUT_HTML = Path("presentacion-ingenieria-prompts-docente-narrada.html")
CACHE_DIR = Path("build/audio_cache/prompts_docente")
CACHE_DIR.mkdir(parents=True, exist_ok=True)

SLIDES = [
    {
        "id": 1,
        "badge": "01 · PORTADA",
        "title": "Ingeniería de Prompts para la Práctica Docente",
        "subtitle": "De los pedidos aislados a las directivas de sistema para diseñar con IA",
        "narration": "Bienvenidos a esta presentación sobre Ingeniería de Prompts para la Práctica Docente. En doce diapositivas vamos a recorrer cómo pasar de pedidos aislados a directivas de sistema consistentes, usando el marco P T C F, técnicas de ejemplificación, control de parámetros y plantillas agnósticas.",
        "cards": [
            ("Propósito", "Estandarizar criterios pedagógicos sin perder control docente."),
            ("Enfoque", "Arquitectura modular, ejemplos calibrados y portabilidad."),
            ("Audiencia", "Docentes universitarios y terciarios que diseñan con IA."),
        ],
    },
    {
        "id": 2,
        "badge": "02 · EL PROBLEMA",
        "title": "Límites del Prompting Suelto",
        "subtitle": "Por qué las instrucciones aisladas generan variabilidad e inconsistencia",
        "narration": "Trabajar con instrucciones sueltas obliga al docente a repetir manualmente secuencias de indicaciones en cada unidad o ciclo lectivo. El resultado es inconsistencia: ante una misma fuente, cambian la cantidad de conceptos, el formato de salida y la dificultad.",
        "cards": [
            ("Repetición", "Reescribir criterios en cada clase o cuatrimestre."),
            ("Inconsistencia", "Pérdida de criterios pedagógicos entre sesiones."),
            ("Variabilidad", "Cambios imprevistos de formato, extensión y nivel."),
        ],
    },
    {
        "id": 3,
        "badge": "03 · SISTEMATIZACIÓN",
        "title": "Cadena de Pensamiento y Directivas de Sistema",
        "subtitle": "Pasar de usar IA de forma puntual a diseñar con IA",
        "narration": "Aunque los modelos actuales razonan paso a paso de forma nativa, explicitar pasos sigue siendo clave en tareas técnicas como transformar reactivos en HTML interactivo o bancos GIFT para Moodle. Las directivas de sistema fijan reglas persistentes y puntos de validación manual.",
        "cards": [
            ("Chain of Thought", "Encadenamiento explícito para tareas técnicas y estructuradas."),
            ("System Prompts", "Instrucciones persistentes con pasos, restricciones y criterios."),
            ("Checkpoints", "Puntos de validación humana antes de pasar a la entrega final."),
        ],
    },
    {
        "id": 4,
        "badge": "04 · ARQUITECTURA PTCF",
        "title": "Marco Persona, Tarea, Contexto y Formato",
        "subtitle": "Cuatro pilares modulares para darle un mapa completo al modelo",
        "narration": "El marco P T C F organiza cualquier instrucción en cuatro pilares antes de procesar los datos. Persona define el rol y tono; Tarea formula la acción verificable; Contexto aporta la fuente y límites; y Formato especifica la estructura exacta de salida.",
        "cards": [
            ("P · Persona", "Identidad, nivel de especialización y tono requerido."),
            ("T · Tarea", "Acción concreta y verificable, sin verbos vagos."),
            ("C · Contexto y F · Formato", "Audiencia, fuente base, restricciones y estructura exacta."),
        ],
    },
    {
        "id": 5,
        "badge": "05 · COMPARATIVA PTCF",
        "title": "PTCF en la Práctica Docente",
        "subtitle": "Diferencia entre un pedido vago y una directiva estructurada",
        "narration": "Comparemos dos pedidos. Un pedido vago como 'haceme preguntas sobre este texto' produce resultados impredecibles. Con P T C F definimos al diseñador instruccional, la acción de crear cinco preguntas de opción múltiple, la fuente cerrada y la salida en formato GIFT.",
        "cards": [
            ("Pedido Vago", "\"Haceme unas preguntas sobre este texto para mis alumnos.\""),
            ("Con PTCF", "Rol experto + acción exacta + audiencia + fuente cerrada."),
            ("Resultado", "Salida lista en tabla Markdown, JSON o banco GIFT de Moodle."),
        ],
    },
    {
        "id": 6,
        "badge": "06 · EJEMPLIFICACIÓN",
        "title": "Zero-Shot vs. Few-Shot Prompting",
        "subtitle": "Cuándo confiar en el entrenamiento general y cuándo dar ejemplos",
        "narration": "En Zero-shot damos solo la descripción de la tarea sin ejemplos: es rápido y económico para lluvia de ideas o resúmenes simples. En cambio, cuando exigimos rúbricas institucionales o formatos rígidos, necesitamos Few-shot para fijar el patrón.",
        "cards": [
            ("Zero-Shot", "Sin ejemplos previos. Ideal para prototipado rápido y consultas."),
            ("Limitación", "Pierde consistencia ante rúbricas estrictas o formatos rígidos."),
            ("Few-Shot", "Incluye ejemplos entrada-salida para replicar el criterio docente."),
        ],
    },
    {
        "id": 7,
        "badge": "07 · FEW-SHOT EN DOCENCIA",
        "title": "Estandarizar Criterios con 3 a 5 Ejemplos",
        "subtitle": "Aprendizaje en contexto sin reentrenar el modelo",
        "narration": "Incluir entre tres y cinco pares de entrada y salida permite estandarizar consignas, distractores plausibles, nivel cognitivo y retroalimentación formativa. Eso sí: conviene equilibrar los ejemplos, cubrir casos borde y evitar ejemplos ruidosos.",
        "cards": [
            ("3 a 5 Ejemplos", "Cantidad óptima para fijar tono, taxonomía y distractores."),
            ("Equilibrio", "Cubrir casos borde sin sesgar ni saturar el presupuesto de tokens."),
            ("Calidad", "Ejemplos mal etiquetados degradan la precisión de toda la salida."),
        ],
    },
    {
        "id": 8,
        "badge": "08 · HIPERPARÁMETROS I",
        "title": "Control de Temperatura",
        "subtitle": "Regular la aleatoriedad para evitar 'cambios de humor' del modelo",
        "narration": "La temperatura regula qué tan predecible o creativa es la respuesta. Valores bajos entre cero y cero punto tres son ideales para bancos GIFT, JSON y corrección con rúbricas. Valores medios equilibran fluidez en guiones, y valores altos sirven para lluvia de ideas.",
        "cards": [
            ("0.0 – 0.3 · Precisión", "Determinista y repetible. Ideal para GIFT, JSON y rúbricas."),
            ("0.4 – 0.7 · Equilibrio", "Fidelidad y fluidez para síntesis teóricas y guiones."),
            ("0.8 – 1.2+ · Creatividad", "Alta diversidad para casos narrativos; sobre 1.3 pierde coherencia."),
        ],
    },
    {
        "id": 9,
        "badge": "09 · HIPERPARÁMETROS II",
        "title": "Top-K y Longitud de Salida (Max Tokens)",
        "subtitle": "Acotar candidatos léxicos y evitar respuestas cortadas",
        "narration": "Top-K restringe la selección del siguiente token a los K candidatos más probables, evitando términos absurdos; lo soportan Gemini y Claude, mientras OpenAI usa Top-P. Además, calibrar max tokens evita cortes abruptos: poco para clasificar, amplio para guiones o código.",
        "cards": [
            ("Top-K", "Fija K candidatos (ej. 40 o 1–10). Soportado en Gemini y Claude."),
            ("Clasificación (10–50)", "Límite ajustado para etiquetas, puntajes o categorías."),
            ("Guiones/Código (1000–4000)", "Margen amplio para lecturas modulares sin cortes."),
        ],
    },
    {
        "id": 10,
        "badge": "10 · PORTABILIDAD",
        "title": "Plantillas Agnósticas entre Modelos",
        "subtitle": "Instrucciones portables para Gemini, Claude, ChatGPT y modelos locales",
        "narration": "Un diseño docente sólido no debe quedar atado a un único proveedor. Las plantillas agnósticas prescinden de sintaxis propietaria y usan bloques explícitos en Markdown, permitiendo probar el mismo asistente en paralelo en Gemini y Claude.",
        "cards": [
            ("Sin Sintaxis Propietaria", "Bloques universales legibles por cualquier modelo de lenguaje."),
            ("Testeo Comparativo", "Matrices de prueba en paralelo entre dos o más plataformas."),
            ("Mantenibilidad", "Fácil de versionar, compartir y auditar entre cátedras."),
        ],
    },
    {
        "id": 11,
        "badge": "11 · PLANTILLA MAESTRA",
        "title": "Anatomía de la Plantilla Agnóstica",
        "subtitle": "Estructura estándar: PTCF + Restricciones + Few-shot + Formato",
        "narration": "La plantilla maestra combina seis bloques claros: Rol, Objetivo, Contexto y Audiencia, Reglas y Restricciones como no inventar bibliografía, Ejemplos de referencia opcionales y Formato de salida estricto. Así garantizamos trazabilidad y calidad.",
        "cards": [
            ("# ROL y # OBJETIVO", "Especialidad docente y acción concreta sobre la fuente."),
            ("# CONTEXTO y # REGLAS", "Perfil estudiantil y prohibición de inventar datos externos."),
            ("# EJEMPLOS y # FORMATO", "Casos de referencia y estructura exacta de entrega."),
        ],
    },
    {
        "id": 12,
        "badge": "12 · CIERRE Y CHECKLIST",
        "title": "De Usar IA a Diseñar con IA",
        "subtitle": "Checklist rápido antes de llevar un prompt al aula",
        "narration": "Para cerrar, recuerda cuatro verificaciones antes de usar un prompt en tu materia: define el marco P T C F, agrega tres a cinco ejemplos si el formato es estricto, baja la temperatura para tareas factuales o GIFT, y usa una plantilla agnóstica. ¡Éxitos en tu práctica docente!",
        "cards": [
            ("1. Estructura PTCF", "¿Están claros el rol, la tarea, la fuente y el formato?"),
            ("2. Ejemplos y Parámetros", "¿Calibraste Few-shot, temperatura y max_tokens?"),
            ("3. Validación Humana", "¿Incluiste checkpoints y pruebas en más de un modelo?"),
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
    for idx, s in enumerate(SLIDES):
        cards_html = "\n".join(
            f'''        <div class="card">
          <h3>{title}</h3>
          <p>{desc}</p>
        </div>'''
            for title, desc in s["cards"]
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

    slides_json = json.dumps(
        [{"id": s["id"], "title": s["title"], "narration": s["narration"], "audio": audio_map[s["id"]]} for s in SLIDES],
        ensure_ascii=False,
    )

    html = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Ingeniería de Prompts para la Práctica Docente — Presentación Narrada</title>
<style>
  :root {{
    --bg: #0b1020;
    --surface: #121a30;
    --surface-2: #19233f;
    --accent: #38bdf8;
    --accent-2: #818cf8;
    --text: #f1f5f9;
    --muted: #94a3b8;
    --border: rgba(148, 163, 184, 0.22);
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 100%; height: 100%;
    background: #050811;
    color: var(--text);
    font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
    overflow: hidden;
  }}
  .viewport {{
    width: 100vw; height: 100vh;
    display: flex; align-items: center; justify-content: center;
    position: relative;
  }}
  .stage {{
    width: 1920px; height: 1080px;
    background: radial-gradient(circle at 18% 18%, #162244 0%, var(--bg) 62%);
    position: relative;
    transform-origin: center center;
    box-shadow: 0 25px 80px rgba(0, 0, 0, 0.65);
    overflow: hidden;
    border: 1px solid var(--border);
  }}
  .slide {{
    position: absolute; inset: 0;
    padding: 96px 120px 150px 120px;
    display: none;
    flex-direction: column;
    justify-content: center;
  }}
  .slide.active {{ display: flex; }}
  .badge {{
    display: inline-block;
    align-self: flex-start;
    padding: 10px 22px;
    border-radius: 999px;
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.4);
    color: var(--accent);
    font-size: 22px;
    font-weight: 700;
    letter-spacing: 0.08em;
    margin-bottom: 28px;
  }}
  h1 {{
    font-size: 72px;
    line-height: 1.1;
    font-weight: 800;
    letter-spacing: -0.02em;
    margin-bottom: 22px;
    background: linear-gradient(135deg, #ffffff 0%, #cbd5e1 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }}
  .subtitle {{
    font-size: 34px;
    line-height: 1.38;
    color: var(--muted);
    max-width: 1400px;
    margin-bottom: 56px;
  }}
  .cards-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 32px;
  }}
  .card {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 24px;
    padding: 38px 34px;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.28);
  }}
  .card h3 {{
    font-size: 30px;
    color: var(--accent);
    margin-bottom: 16px;
    font-weight: 700;
  }}
  .card p {{
    font-size: 26px;
    line-height: 1.45;
    color: var(--text);
  }}
  .subtitles-bar {{
    position: absolute;
    left: 120px; right: 120px; bottom: 112px;
    background: rgba(11, 16, 32, 0.9);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 18px 28px;
    font-size: 25px;
    line-height: 1.4;
    color: #e2e8f0;
    text-align: center;
    display: none;
  }}
  .subtitles-bar.visible {{ display: block; }}
  .controls {{
    position: absolute;
    left: 0; right: 0; bottom: 0;
    height: 88px;
    background: rgba(15, 23, 42, 0.92);
    border-top: 1px solid var(--border);
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 48px;
    font-size: 20px;
  }}
  .ctrl-group {{ display: flex; align-items: center; gap: 14px; }}
  button, select {{
    background: var(--surface-2);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px 18px;
    font-size: 19px;
    cursor: pointer;
  }}
  button:hover {{ border-color: var(--accent); }}
  .counter {{ color: var(--muted); font-variant-numeric: tabular-nums; min-width: 90px; text-align: center; }}
  .drawer {{
    position: absolute;
    top: 0; right: 0; bottom: 88px;
    width: 520px;
    background: rgba(15, 23, 42, 0.97);
    border-left: 1px solid var(--border);
    padding: 36px;
    overflow-y: auto;
    display: none;
    z-index: 20;
  }}
  .drawer.open {{ display: block; }}
  .drawer h2 {{ font-size: 28px; margin-bottom: 16px; color: var(--accent); }}
  .drawer p {{ font-size: 22px; line-height: 1.55; color: #e2e8f0; }}
  @media print {{
    .controls, .drawer, .subtitles-bar {{ display: none !important; }}
    .stage {{ transform: none !important; width: 100%; height: auto; box-shadow: none; border: none; }}
    .slide {{ display: flex !important; position: relative; page-break-after: always; min-height: 100vh; }}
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
      </div>
      <div class="ctrl-group">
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
  const subsBar = document.getElementById("subtitlesBar");
  const scriptDrawer = document.getElementById("scriptDrawer");
  const scriptText = document.getElementById("scriptText");

  let current = 0;
  let audio = new Audio();
  let isPlaying = false;

  function scaleStage() {{
    const scale = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
    stage.style.transform = `scale(${{scale}})`;
  }}
  window.addEventListener("resize", scaleStage);
  scaleStage();

  function renderSlide(idx, autoplay = false) {{
    current = (idx + sections.length) % sections.length;
    sections.forEach((sec, i) => sec.classList.toggle("active", i === current));
    const data = SLIDES_DATA[current];
    counterEl.textContent = `${{current + 1}} / ${{sections.length}}`;
    subsBar.textContent = data.narration;
    scriptText.textContent = data.narration;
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

  document.getElementById("prevBtn").onclick = () => renderSlide(current - 1, isPlaying);
  document.getElementById("nextBtn").onclick = () => renderSlide(current + 1, isPlaying);
  playBtn.onclick = togglePlay;
  rateSelect.onchange = () => {{ audio.playbackRate = parseFloat(rateSelect.value); }};
  document.getElementById("subsBtn").onclick = () => subsBar.classList.toggle("visible");
  document.getElementById("scriptBtn").onclick = () => scriptDrawer.classList.toggle("open");

  window.addEventListener("keydown", (e) => {{
    if (e.key === "ArrowRight") renderSlide(current + 1, isPlaying);
    else if (e.key === "ArrowLeft") renderSlide(current - 1, isPlaying);
    else if (e.key.toLowerCase() === "p") togglePlay();
    else if (e.key.toLowerCase() === "s") subsBar.classList.toggle("visible");
    else if (e.key.toLowerCase() === "g") scriptDrawer.classList.toggle("open");
    else if (e.key === "Escape") scriptDrawer.classList.remove("open");
  }});

  renderSlide(0, false);
</script>
</body>
</html>'''
    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"Generado: {OUT_HTML} ({len(SLIDES)} diapositivas)")


if __name__ == "__main__":
    audios = asyncio.run(synth_all())
    build_html(audios)
