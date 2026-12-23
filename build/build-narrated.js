/**
 * Genera presentacion-estructura-tripartita-narrada.html a partir de
 * presentacion-estructura-tripartita-video.html (sin modificarla)
 * inyectando los 12 audios MP3 Base64 (es-AR-TomasNeural) y un reproductor
 * de voz en off sincronizado con las diapositivas.
 */
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const SRC_HTML = path.join(ROOT, 'presentacion-estructura-tripartita-video.html');
const B64_JSON = path.join(__dirname, 'narration_b64.json');
const OUT_HTML = path.join(ROOT, 'presentacion-estructura-tripartita-narrada.html');

if (!fs.existsSync(B64_JSON)) {
  throw new Error('Falta build/narration_b64.json. Ejecutá primero: python build/generate_narration.py');
}

const tracks = JSON.parse(fs.readFileSync(B64_JSON, 'utf8'));
let html = fs.readFileSync(SRC_HTML, 'utf8');

// 1. Actualizar título y badge de portada
html = html.replace(
  '<title>Estructura Tripartita del Aula Virtual — Versión Video (con Guión)</title>',
  '<title>Estructura Tripartita del Aula Virtual — Versión Narrada (Voz en Off)</title>'
);
html = html.replace(
  /Versión Video · Con Guión \([^)]+\)/,
  'Versión Narrada · Voz en Off (es-AR-TomasNeural)'
);

// 2. Estilos del reproductor de voz en off en la barra inferior
const narrationCss = `
.narr-bar { display: inline-flex; align-items: center; gap: 8px; }
.narr-play-btn { background: #177245 !important; color: #fff !important; }
.narr-play-btn.playing { background: #c84b29 !important; }
.narr-progress-wrap { width: 92px; height: 6px; background: rgba(255,255,255,0.18); border-radius: 999px; overflow: hidden; cursor: pointer; }
.narr-progress-fill { height: 100%; width: 0%; background: #4ade80; transition: width 0.15s linear; }
.narr-select {
    background: rgba(255,255,255,0.1); color: #fff; border: 1px solid rgba(255,255,255,0.2);
    border-radius: 999px; padding: 5px 10px; font-size: 12px; font-family: var(--font-mono); cursor: pointer;
}
.narr-select option { background: #131720; color: #fff; }
.narr-toggle.on { background: #214db0 !important; }
`;
html = html.replace('</style>', narrationCss + '\n</style>');

// 3. Inyectar controles de narración en .deck-controls
const controlsNeedle = '<button id="scriptBtn" title="Mostrar/Ocultar Guión (G)">Guión [G]</button>';
const narrationControls = `
  <span class="narr-bar">
    <button id="narrPlayBtn" class="narr-play-btn" title="Reproducir / Pausar voz en off (P)">▶ Narrar [P]</button>
    <div class="narr-progress-wrap" id="narrProgressWrap" title="Progreso del audio">
      <div class="narr-progress-fill" id="narrProgressFill"></div>
    </div>
    <span id="narrTime" class="ctrl-mono">0:00</span>
    <select id="narrRate" class="narr-select" title="Velocidad de narración">
      <option value="0.9">0.9x</option>
      <option value="1" selected>1.0x</option>
      <option value="1.15">1.15x</option>
      <option value="1.25">1.25x</option>
    </select>
    <button id="narrAutoBtn" class="narr-toggle on" title="Avanzar automáticamente al terminar cada audio">Auto ✓</button>
  </span>
  <span class="ctrl-sep"></span>
  <button id="scriptBtn" title="Mostrar/Ocultar Guión (G)">Guión [G]</button>
`;
if (!html.includes(controlsNeedle)) {
  throw new Error('No se encontró el marcador de controles en el HTML fuente.');
}
html = html.replace(controlsNeedle, narrationControls);

// 4. Inyectar datos Base64 y lógica del reproductor sincronizado
const narrationScript = `
  // --- VOZ EN OFF SINCRONIZADA (Base64 es-AR-TomasNeural) ---
  const NARRATION_TRACKS = ${JSON.stringify(tracks.map(t => t.dataUri))};
  const narrAudio = new Audio();
  const narrPlayBtn = document.getElementById('narrPlayBtn');
  const narrProgressWrap = document.getElementById('narrProgressWrap');
  const narrProgressFill = document.getElementById('narrProgressFill');
  const narrTime = document.getElementById('narrTime');
  const narrRate = document.getElementById('narrRate');
  const narrAutoBtn = document.getElementById('narrAutoBtn');
  let narrAutoAdvance = true;
  let narrWantedPlaying = false;

  function fmtAudioTime(sec) {
    if (!isFinite(sec) || sec < 0) return '0:00';
    const m = Math.floor(sec / 60);
    const s = Math.floor(sec % 60);
    return m + ':' + String(s).padStart(2, '0');
  }

  function updateNarrUI() {
    const playing = !narrAudio.paused && !narrAudio.ended;
    narrPlayBtn.textContent = playing ? '⏸ Pausar [P]' : '▶ Narrar [P]';
    narrPlayBtn.classList.toggle('playing', playing);
    const pct = narrAudio.duration ? (narrAudio.currentTime / narrAudio.duration) * 100 : 0;
    narrProgressFill.style.width = pct.toFixed(1) + '%';
    narrTime.textContent = fmtAudioTime(narrAudio.currentTime);
  }

  function loadSlideAudio(idx, autoplay) {
    narrAudio.pause();
    narrAudio.src = NARRATION_TRACKS[idx] || '';
    narrAudio.playbackRate = Number(narrRate.value) || 1;
    narrProgressFill.style.width = '0%';
    narrTime.textContent = '0:00';
    if (autoplay) {
      narrAudio.play().catch(() => { narrWantedPlaying = false; updateNarrUI(); });
    }
    updateNarrUI();
  }

  function toggleNarration() {
    if (narrAudio.paused || narrAudio.ended) {
      if (!narrAudio.src) loadSlideAudio(current, false);
      narrWantedPlaying = true;
      narrAudio.play().catch(() => { narrWantedPlaying = false; });
    } else {
      narrWantedPlaying = false;
      narrAudio.pause();
    }
    updateNarrUI();
  }

  narrPlayBtn.addEventListener('click', toggleNarration);
  narrRate.addEventListener('change', () => { narrAudio.playbackRate = Number(narrRate.value) || 1; });
  narrAutoBtn.addEventListener('click', () => {
    narrAutoAdvance = !narrAutoAdvance;
    narrAutoBtn.classList.toggle('on', narrAutoAdvance);
    narrAutoBtn.textContent = narrAutoAdvance ? 'Auto ✓' : 'Auto ✗';
  });
  narrProgressWrap.addEventListener('click', (e) => {
    if (!narrAudio.duration) return;
    const rect = narrProgressWrap.getBoundingClientRect();
    const ratio = Math.max(0, Math.min(1, (e.clientX - rect.left) / rect.width));
    narrAudio.currentTime = ratio * narrAudio.duration;
    updateNarrUI();
  });

  narrAudio.addEventListener('timeupdate', updateNarrUI);
  narrAudio.addEventListener('play', updateNarrUI);
  narrAudio.addEventListener('pause', updateNarrUI);
  narrAudio.addEventListener('ended', () => {
    if (narrAutoAdvance && current < slides.length - 1) {
      showSlide(current + 1);
    } else {
      narrWantedPlaying = false;
      updateNarrUI();
    }
  });

  // Enganchar showSlide para sincronizar audio al cambiar de diapositiva
  const _origShowSlide = showSlide;
  showSlide = function(idx) {
    _origShowSlide(idx);
    loadSlideAudio(current, narrWantedPlaying);
  };
  loadSlideAudio(0, false);

  document.addEventListener('keydown', (e) => {
    if (e.target && (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA' || e.target.tagName === 'SELECT')) return;
    if (e.key.toLowerCase() === 'p') {
      e.preventDefault();
      toggleNarration();
    }
  });
`;

const endScriptNeedle = '  // Init\n  updateExploreUI();\n  showSlide(0);';
if (!html.includes(endScriptNeedle)) {
  throw new Error('No se encontró el bloque Init en el HTML fuente.');
}
html = html.replace(endScriptNeedle, narrationScript + '\n' + endScriptNeedle);

fs.writeFileSync(OUT_HTML, html, 'utf8');
console.log('Generada versión NARRADA:', OUT_HTML, '(' + fs.statSync(OUT_HTML).size + ' bytes)');
