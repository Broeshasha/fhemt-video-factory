"""Chatterbox Multilingual V3 (MIT). Built-in default voice (conds.pt), no reference clip.
Style comes from the exaggeration / cfg_weight settings (see README of resemble-ai/chatterbox).
Note: Chatterbox adds an inaudible Perth watermark to every output.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from common import load_lines, finish_clip, record_skip, Timer, tmp_wav, threads  # noqa: E402

import torchaudio as ta  # noqa: E402
from chatterbox.mtl_tts import ChatterboxMultilingualTTS  # noqa: E402

MODEL = "chatterbox_v3"
STYLE = {
    # README: expressive -> exaggeration ~0.7+, cfg_weight ~0.3; defaults 0.5/0.5 for normal speech.
    "emotional":    dict(exaggeration=0.8, cfg_weight=0.3, temperature=0.8),
    "simple":       dict(exaggeration=0.35, cfg_weight=0.5, temperature=0.7),
    "storytelling": dict(exaggeration=0.55, cfg_weight=0.4, temperature=0.8),
}


def main():
    threads()
    m = ChatterboxMultilingualTTS.from_pretrained(device="cpu", t3_model="v3")
    for line in load_lines({"ar", "fr", "en"}):
        try:
            raw = tmp_wav(MODEL, line["id"])
            with Timer() as t:
                wav = m.generate(line["spoken"], language_id=line["lang"], **STYLE[line["style"]])
            ta.save(str(raw), wav, m.sr)
            finish_clip(MODEL, line, raw, t.s, {"settings": STYLE[line["style"]], "native_sr": m.sr})
        except Exception as e:  # keep going, report the failure
            record_skip(MODEL, line, repr(e)[:300])


if __name__ == "__main__":
    main()
