"""Piper baseline (engine GPL-3.0, used only as a command-line tool; voices checked one by one in LICENCES.md).
Piper has no emotion control: we only change the speed (length_scale) per style.
"""
import sys
import urllib.request
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from common import load_lines, finish_clip, record_skip, Timer, tmp_wav  # noqa: E402

from piper import PiperVoice  # noqa: E402

try:
    from piper import SynthesisConfig  # noqa: E402
except ImportError:  # older API
    SynthesisConfig = None

MODEL = "piper"
BASE = "https://huggingface.co/rhasspy/piper-voices/resolve/main/"
VOICES = {  # commercial-use voices only (see LICENCES.md)
    "ar": "ar/ar_JO/clartts/medium/ar_JO-clartts-medium",
    "fr": "fr/fr_FR/siwis/medium/fr_FR-siwis-medium",
    "en": "en/en_US/ljspeech/high/en_US-ljspeech-high",
}
SPEED = {"emotional": 0.95, "simple": 1.12, "storytelling": 1.05}
VDIR = Path.home() / ".cache" / "piper-voices"


def get_voice(path):
    VDIR.mkdir(parents=True, exist_ok=True)
    name = path.split("/")[-1]
    for ext in (".onnx", ".onnx.json"):
        dst = VDIR / (name + ext)
        if not dst.exists():
            urllib.request.urlretrieve(BASE + path + ext, dst)
    mc = VDIR / (name + ".MODEL_CARD")
    if not mc.exists():
        urllib.request.urlretrieve(BASE + path.rsplit("/", 1)[0] + "/MODEL_CARD", mc)
    return PiperVoice.load(str(VDIR / (name + ".onnx")))


def main():
    voices = {}
    for line in load_lines(set(VOICES)):
        try:
            lang = line["lang"]
            if lang not in voices:
                voices[lang] = get_voice(VOICES[lang])
            raw = tmp_wav(MODEL, line["id"])
            ls = SPEED[line["style"]]
            with Timer() as t:
                with wave.open(str(raw), "wb") as wf:
                    if SynthesisConfig is not None:
                        voices[lang].synthesize_wav(line["spoken"], wf, syn_config=SynthesisConfig(length_scale=ls))
                    else:
                        voices[lang].synthesize(line["spoken"], wf, length_scale=ls)
            finish_clip(MODEL, line, raw, t.s, {"voice": VOICES[lang].split("/")[-1], "length_scale": ls})
        except Exception as e:
            record_skip(MODEL, line, repr(e)[:300])


if __name__ == "__main__":
    main()
