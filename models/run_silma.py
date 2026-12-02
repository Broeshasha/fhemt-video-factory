"""SILMA TTS (code MIT, weights Apache-2.0). Arabic MSA + English.
Voice-copy model: it needs a reference clip. We use ONLY the bundled 'silma-ref-voice-commercial.wav',
which the SILMA README allows for commercial use. (The other bundled clip 'ar.ref.24k.wav' is
demo-only per the README and is NOT used.)
With one reference clip we cannot change the mood, so styles only change the speed.
"""
import sys
from importlib.resources import files
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from common import load_lines, finish_clip, record_skip, Timer, tmp_wav, threads  # noqa: E402

from silma_tts.api import SilmaTTS  # noqa: E402

MODEL = "silma"
REF = str(files("silma_tts").joinpath("infer/ref_audio_samples/silma-ref-voice-commercial.wav"))
SPEED = {"emotional": 1.05, "simple": 0.9, "storytelling": 0.95}


def main():
    threads()
    tts = SilmaTTS(device="cpu")
    for line in load_lines({"ar", "en"}):
        try:
            raw = tmp_wav(MODEL, line["id"])
            with Timer() as t:
                tts.infer(ref_file=REF, ref_text=None, gen_text=line["spoken"], file_wave=str(raw),
                          seed=1234, speed=SPEED[line["style"]])
            finish_clip(MODEL, line, raw, t.s, {"ref": "silma-ref-voice-commercial.wav", "speed": SPEED[line["style"]]})
        except Exception as e:
            record_skip(MODEL, line, repr(e)[:300])


if __name__ == "__main__":
    main()
