"""Shared helpers for the voice bake-off (runs on GitHub Actions, not on the laptop)."""
import json
import os
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINES = ROOT / "lines" / "lines.json"
OUT = ROOT / "out"


def load_lines(langs):
    data = json.loads(LINES.read_text(encoding="utf-8"))
    return [l for l in data["lines"] if l["lang"] in langs]


def finish_clip(model, line, raw_wav, seconds, extra=None):
    """Convert raw output to mono 48 kHz WAV + MP3 and record metrics."""
    d = OUT / model
    d.mkdir(parents=True, exist_ok=True)
    wav = d / f"{line['id']}.wav"
    mp3 = d / f"{line['id']}.mp3"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw_wav),
                    "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", str(wav)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav),
                    "-ac", "1", "-ar", "48000", "-b:a", "128k", str(mp3)], check=True)
    dur = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(wav)],
        capture_output=True, text=True, check=True).stdout.strip())
    rec = {
        "model": model, "id": line["id"], "lang": line["lang"], "style": line["style"],
        "render_s": round(seconds, 2), "audio_s": round(dur, 2),
        "wav_kb": round(wav.stat().st_size / 1024), "mp3_kb": round(mp3.stat().st_size / 1024),
    }
    if extra:
        rec.update(extra)
    with open(d / "metrics.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"[{model}] {line['id']}: render {rec['render_s']} s, audio {rec['audio_s']} s", flush=True)
    return rec


def record_skip(model, line, reason):
    d = OUT / model
    d.mkdir(parents=True, exist_ok=True)
    with open(d / "metrics.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"model": model, "id": line["id"], "lang": line["lang"],
                            "style": line["style"], "error": reason}, ensure_ascii=False) + "\n")
    print(f"[{model}] {line['id']}: FAILED {reason}", flush=True)


class Timer:
    def __enter__(self):
        self.t = time.perf_counter()
        return self

    def __exit__(self, *a):
        self.s = time.perf_counter() - self.t


def tmp_wav(model, line_id):
    d = OUT / "_raw" / model
    d.mkdir(parents=True, exist_ok=True)
    return d / f"{line_id}.wav"


def threads():
    try:
        import torch
        torch.set_num_threads(os.cpu_count() or 4)
    except Exception:
        pass
