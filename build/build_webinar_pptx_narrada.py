import asyncio
import base64
import io
import json
import mimetypes
import re
from pathlib import Path
import edge_tts

try:
    from PIL import Image
except ImportError:
    Image = None

VOICE = "es-AR-ElenaNeural"
EXTRACT_DIR = Path("build/pptx_extract/webinar25_6")
EXTRACTED_JSON = EXTRACT_DIR / "extracted-slides.json"
SCRIPT_MD = Path("docs/guion-webinar-25-6.md")
OUT_HTML = Path("presentacion-webinar-25-6-narrada.html")
CACHE_DIR = Path("build/audio_cache/webinar25_6")
CACHE_DIR.mkdir(parents=True, exist_ok=True)
MAX_IMG_DIM = 1400
JPEG_QUALITY = 76


def load_script_md(md_path: Path) -> tuple[dict, dict]:
    if not md_path.exists():
        return {}, {}
    text = md_path.read_text(encoding="utf-8")
    sections = re.split(r"^##\s+Slide\s+(\d+)(?:\s*[·\-:]\s*([^\n]+))?\n", text, flags=re.MULTILINE)
    scripts = {}
    titles = {}
    for i in range(1, len(sections) - 2, 3):
        num = int(sections[i])
        heading = (sections[i + 1] or "").strip()
        body = sections[i + 2].strip()
        if heading:
            titles[num] = heading
        scripts[num] = " ".join(line.strip() for line in body.splitlines() if line.strip())
    return scripts, titles


def img_to_data_uri(rel_path) -> str:
    if isinstance(rel_path, dict):
        rel_path = rel_path.get("path") or rel_path.get("file") or rel_path.get("filename") or ""
    if not rel_path:
        return ""
    p = EXTRACT_DIR / rel_path
    if not p.exists():
        return ""
    if Image is not None:
        try:
            with Image.open(p) as im:
                if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
                    bg = Image.new("RGB", im.size, (255, 255, 255))
                    rgba = im.convert("RGBA")
                    bg.paste(rgba, mask=rgba.split()[3])
                    im = bg
                else:
                    im = im.convert("RGB")
                if max(im.size) > MAX_IMG_DIM:
                    im.thumbnail((MAX_IMG_DIM, MAX_IMG_DIM), Image.LANCZOS)
                buf = io.BytesIO()
                im.save(buf, format="JPEG", quality=JPEG_QUALITY, optimize=True)
                b64 = base64.b64encode(buf.getvalue()).decode("ascii")
                return f"data:image/jpeg;base64,{b64}"
        except Exception:
            pass
    mime, _ = mimetypes.guess_type(str(p))
    mime = mime or "image/png"
    b64 = base64.b64encode(p.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def build_narration(slide: dict, idx: int, md_scripts: dict) -> str:
    sid = idx + 1
    if sid in md_scripts and md_scripts[sid]:
        return md_scripts[sid]
    notes = (slide.get("notes") or "").strip()
    if notes:
        return notes
    title = (slide.get("title") or "").strip()
    texts = [t.strip() for t in (slide.get("content") or slide.get("text") or []) if isinstance(t, str) and t.strip()]
    parts = []
    if title:
        parts.append(title)
    if texts:
        parts.append(". ".join(texts))
    if parts:
        return f"Diapositiva {sid}. " + ". ".join(parts)
    return f"Diapositiva {sid} de la presentación."


async def synth_all(slides_data):
    audio_map = {}
    for s in slides_data:
        mp3_path = CACHE_DIR / f"slide_{s['id']:02d}.mp3"
        if not mp3_path.exists():
            comm = edge_tts.Communicate(s["narration"], VOICE)
            await comm.save(str(mp3_path))
        b64 = base64.b64encode(mp3_path.read_bytes()).decode("ascii")
        audio_map[s["id"]] = f"data:audio/mpeg;base64,{b64}"
    return audio_map


def build_html(slides_raw):
    md_scripts, md_titles = load_script_md(SCRIPT_MD)
    slides_data = []
    sections_html = []
    index_items = []

    for idx, s in enumerate(slides_raw):
        sid = idx + 1
        title = (s.get("title") or "").strip() or md_titles.get(sid) or f"Diapositiva {sid}"
        narration = build_narration(s, idx, md_scripts)
        slides_data.append({"id": sid, "title": title, "narration": narration})

        imgs = s.get("images") or []
        imgs_html = "\n".join(
            f'<img src="{img_to_data_uri(im)}" alt="Slide {sid} imagen" class="pptx-img" />'
            for im in imgs if img_to_data_uri(im)
        )
        texts = [t.strip() for t in (s.get("content") or s.get("text") or []) if isinstance(t, str) and t.strip()]
        texts_html = "\n".join(f"<p>{t}</p>" for t in texts)
        title_html = f"<h2>{s['title']}</h2>" if (s.get("title") or "").strip() else ""
        active_cls = " active" if idx == 0 else ""

        sections_html.append(f'''    <section class="slide{active_cls}" data-index="{idx}" data-id="{sid}">
      <div class="pptx-canvas">
        {title_html}
        <div class="pptx-images">{imgs_html}</div>
        {f'<div class="pptx-texts">{texts_html}</div>' if texts_html else ''}
      </div>
    </section>''')
        index_items.append(f'<button class="idx-item" data-jump="{idx}"><span>{sid:02d}</span> {title[:48]}</button>')

    audios = asyncio.run(synth_all(slides_data))
    for item in slides_data:
        item["audio"] = audios[item["id"]]

    slides_json = json.dumps(slides_data, ensure_ascii=False)

    html = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Pasos del Webinar 25.6 — Presentación Narrada</title>
<style>
  :root {{
    --bg: #0f172a;
    --surface: #1e293b;
    --text: #f8fafc;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --border: rgba(148, 163, 184, 0.25);
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 100%; height: 100%;
    background: #020617;
    color: var(--text);
    font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
    overflow: hidden;
  }}
  .viewport {{
    width: 100vw; height: 100vh;
    display: flex; align-items: center; justify-content: center;
  }}
  .stage {{
    width: 1920px; height: 1080px;
    background: #ffffff;
    position: relative;
    transform-origin: center center;
    box-shadow: 0 25px 80px rgba(0, 0, 0, 0.7);
    overflow: hidden;
  }}
  .slide {{
    position: absolute;
    inset: 0 0 88px 0;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 36px 56px;
    opacity: 0;
    visibility: hidden;
    pointer-events: none;
    transition: opacity 0.3s ease;
    background: #ffffff;
    color: #0f172a;
  }}
  .slide.active {{
    opacity: 1;
    visibility: visible;
    pointer-events: auto;
  }}
  @media (prefers-reduced-motion: reduce) {{
    .slide {{ transition: none; }}
  }}
  .pptx-canvas {{
    width: 100%; height: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 20px;
  }}
  .pptx-canvas h2 {{
    font-size: 46px;
    color: #0f172a;
    text-align: center;
  }}
  .pptx-images {{
    display: flex;
    flex-wrap: wrap;
    gap: 20px;
    align-items: center;
    justify-content: center;
    max-height: 820px;
    width: 100%;
  }}
  .pptx-img {{
    max-width: 100%;
    max-height: 800px;
    object-fit: contain;
    border-radius: 8px;
  }}
  .pptx-texts {{
    font-size: 26px;
    line-height: 1.4;
    color: #1e293b;
    max-width: 1400px;
    text-align: center;
  }}
  .subtitles-bar {{
    position: absolute;
    left: 120px; right: 120px; bottom: 104px;
    background: rgba(15, 23, 42, 0.92);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 14px 24px;
    font-size: 23px;
    line-height: 1.4;
    color: #f8fafc;
    text-align: center;
    display: none;
    z-index: 20;
  }}
  .subtitles-bar.visible {{ display: block; }}
  .progress-wrap {{
    position: absolute;
    left: 0; right: 0; bottom: 88px;
    height: 6px;
    background: rgba(148, 163, 184, 0.25);
    z-index: 25;
  }}
  .progress-fill {{
    height: 100%;
    width: 0%;
    background: var(--accent);
    transition: width 0.12s linear;
  }}
  .controls {{
    position: absolute;
    left: 0; right: 0; bottom: 0;
    height: 88px;
    background: rgba(15, 23, 42, 0.96);
    border-top: 1px solid var(--border);
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 48px;
    font-size: 19px;
    color: var(--text);
  }}
  .ctrl-group {{ display: flex; align-items: center; gap: 12px; }}
  button, select {{
    background: var(--surface);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px 16px;
    font-size: 18px;
    cursor: pointer;
  }}
  button:hover {{ border-color: var(--accent); }}
  .counter {{ color: var(--muted); font-variant-numeric: tabular-nums; min-width: 90px; text-align: center; }}
  .drawer, .modal {{
    position: absolute;
    background: rgba(15, 23, 42, 0.97);
    border: 1px solid var(--border);
    color: var(--text);
    z-index: 30;
    display: none;
  }}
  .drawer {{
    top: 0; right: 0; bottom: 88px;
    width: 500px;
    padding: 34px;
    overflow-y: auto;
  }}
  .drawer.open {{ display: block; }}
  .drawer h2 {{ font-size: 26px; margin-bottom: 14px; color: var(--accent); }}
  .drawer p {{ font-size: 21px; line-height: 1.55; }}
  .modal {{
    inset: 120px 240px 160px 240px;
    border-radius: 22px;
    padding: 40px;
    flex-direction: column;
    justify-content: space-between;
  }}
  .modal.open {{ display: flex; }}
  .modal h2 {{ font-size: 34px; color: var(--accent); margin-bottom: 18px; }}
  .idx-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    max-height: 520px;
    overflow-y: auto;
  }}
  .idx-item {{ text-align: left; padding: 12px 16px; font-size: 17px; }}
  .idx-item span {{ color: var(--accent); font-weight: 700; margin-right: 6px; }}
  @media print {{
    .controls, .drawer, .modal, .subtitles-bar {{ display: none !important; }}
    .stage {{ transform: none !important; width: 100%; height: auto; box-shadow: none; }}
    .slide {{ opacity: 1 !important; visibility: visible !important; position: relative; page-break-after: always; min-height: 100vh; }}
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

    <div class="progress-wrap"><div class="progress-fill" id="progressFill"></div></div>
    <footer class="controls">
      <div class="ctrl-group">
        <button id="prevBtn" title="Anterior (←)">◀ Anterior</button>
        <span class="counter" id="counter">1 / {len(slides_data)}</span>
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
  const progressFill = document.getElementById("progressFill");
  const scriptDrawer = document.getElementById("scriptDrawer");
  const scriptText = document.getElementById("scriptText");
  const indexModal = document.getElementById("indexModal");

  let current = 0;
  let currentSentences = [];
  let audio = new Audio();
  let isPlaying = false;
  let audioCtx = null;

  function splitSentences(text) {{
    const parts = (text || "").split(/(?<=[.!?])\\s+/).map(s => s.trim()).filter(Boolean);
    return parts.length ? parts : [text || ""];
  }}

  audio.addEventListener("timeupdate", () => {{
    const dur = audio.duration || 0;
    if (dur > 0) {{
      const pct = Math.min(1, Math.max(0, audio.currentTime / dur));
      progressFill.style.width = `${{(pct * 100).toFixed(1)}}%`;
      const idx = Math.min(currentSentences.length - 1, Math.floor(pct * currentSentences.length));
      subsBar.textContent = currentSentences[idx] || "";
    }}
  }});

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
    currentSentences = splitSentences(data.narration);
    subsBar.textContent = currentSentences[0] || "";
    progressFill.style.width = "0%";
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
      indexModal.classList.remove("open");
    }}
  }});

  renderSlide(0, false, false);
</script>
</body>
</html>'''
    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"Generado: {OUT_HTML} ({len(slides_data)} diapositivas)")


if __name__ == "__main__":
    raw = json.loads(EXTRACTED_JSON.read_text(encoding="utf-8"))
    slides_raw = raw["slides"] if isinstance(raw, dict) and "slides" in raw else raw
    build_html(slides_raw)
