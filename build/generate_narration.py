# -*- coding: utf-8 -*-
"""
Genera los 12 audios MP3 de narración en off usando edge-tts (es-AR-TomasNeural)
a partir de los guiones de presentacion-estructura-tripartita-video.html
y los exporta codificados en Base64 a build/narration_b64.json.
"""
import asyncio
import base64
import json
import re
from pathlib import Path
import edge_tts

ROOT = Path(__file__).resolve().parent.parent
VIDEO_HTML = ROOT / "presentacion-estructura-tripartita-video.html"
CACHE_DIR = ROOT / "build" / "audio_cache"
OUT_JSON = ROOT / "build" / "narration_b64.json"

VOICE = "es-AR-TomasNeural"
RATE = "+0%"
PITCH = "-2Hz"


def extract_scripts(html_path: Path):
    text = html_path.read_text(encoding="utf-8")
    m = re.search(r"const VIDEO_SCRIPTS = (\[[\s\S]*?\]);", text)
    if not m:
        raise RuntimeError("No se encontró VIDEO_SCRIPTS en " + str(html_path))
    return json.loads(m.group(1))


async def synthesize_all():
    scripts = extract_scripts(VIDEO_HTML)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    result = []

    for idx, item in enumerate(scripts, start=1):
        mp3_path = CACHE_DIR / f"slide-{idx:02d}.mp3"
        narration_text = item["text"]
        if not mp3_path.exists() or mp3_path.stat().st_size == 0:
            comm = edge_tts.Communicate(narration_text, voice=VOICE, rate=RATE, pitch=PITCH)
            await comm.save(str(mp3_path))
            print(f"[OK] Generado {mp3_path.name} ({mp3_path.stat().st_size} bytes)")
        else:
            print(f"[CACHE] Reutilizado {mp3_path.name}")

        b64 = base64.b64encode(mp3_path.read_bytes()).decode("ascii")
        result.append({
            "slide": idx,
            "dataUri": f"data:audio/mpeg;base64,{b64}",
            "bytes": mp3_path.stat().st_size
        })

    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
    print(f"Exportado {OUT_JSON} con {len(result)} pistas Base64.")


if __name__ == "__main__":
    asyncio.run(synthesize_all())
