"""Habibi-TTS Specialized/MSA and Specialized/ALG (Apache-2.0 per model card) and KasbahTTS-V0
(MIT; files show it is fine-tuned from Specialized/ALG). All are F5-TTS voice-copy models.

Usage: python models/habibi_tts.py habibi_msa | habibi_alg | kasbah

Reference clips: ONLY the bundled Habibi demo clips (assets/MSA.mp3, assets/ALG.wav), test use only,
see LICENCES.md. Unified / SAU / UAE models (non-commercial) are never loaded.
With one reference clip per model we cannot change the mood, so styles only change the speed.
"""
import inspect
import sys
from importlib.resources import files
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from common import load_lines, finish_clip, record_skip, Timer, tmp_wav, threads  # noqa: E402

import soundfile as sf  # noqa: E402
from cached_path import cached_path  # noqa: E402
from hydra.utils import get_class  # noqa: E402
from omegaconf import OmegaConf  # noqa: E402
from f5_tts.infer.utils_infer import load_model, load_vocoder, preprocess_ref_audio_text  # noqa: E402
from habibi_tts.infer.utils_infer import infer_process  # noqa: E402

REF_ALG = ("assets/ALG.wav", "أنيا هكا باغية ناكل هكا أني ن نشوف فيها الحاجة هذيكا.")
REF_MSA = ("assets/MSA.mp3", "كان اللعيب حاضرًا في العديد من الأنشطة والفعاليات المرتبطة بكأس العالم، مما سمح للجماهير بالتفاعل معه والتقاط الصور التذكارية.")
CONF = {
    "habibi_msa": dict(ckpt="hf://SWivid/Habibi-TTS/Specialized/MSA/model_200000.safetensors",
                       vocab="hf://SWivid/Habibi-TTS/Specialized/MSA/vocab.txt", ref=REF_MSA, langs={"ar"}),
    "habibi_alg": dict(ckpt="hf://SWivid/Habibi-TTS/Specialized/ALG/model_100000.safetensors",
                       vocab="hf://SWivid/Habibi-TTS/Specialized/ALG/vocab.txt", ref=REF_ALG, langs={"dz"}),
    "kasbah":     dict(ckpt="hf://Voice213/KasbahTTS-V0/ALGERIA.safetensors",
                       vocab="hf://Voice213/KasbahTTS-V0/vocab.txt", ref=REF_ALG, langs={"dz"}),
}
SPEED = {"emotional": 1.05, "simple": 0.9, "storytelling": 0.95}


def main(name):
    threads()
    c = CONF[name]
    cfg = OmegaConf.load(str(files("f5_tts").joinpath("configs/F5TTS_v1_Base.yaml")))
    cls = get_class(f"f5_tts.model.{cfg.model.backbone}")
    model = load_model(cls, cfg.model.arch, str(cached_path(c["ckpt"])), mel_spec_type="vocos",
                       vocab_file=str(cached_path(c["vocab"])), device="cpu")
    voc = load_vocoder(vocoder_name="vocos", device="cpu")
    ref_audio, ref_text = preprocess_ref_audio_text(str(files("habibi_tts").joinpath(c["ref"][0])), c["ref"][1])
    params = inspect.signature(infer_process).parameters
    for line in load_lines(c["langs"]):
        try:
            raw = tmp_wav(name, line["id"])
            kw = {k: v for k, v in dict(device="cpu", dialect_id=None, speed=SPEED[line["style"]]).items() if k in params}
            with Timer() as t:
                wav, sr, _ = infer_process(ref_audio, ref_text, line["spoken"], model, voc, **kw)
            sf.write(str(raw), wav, sr)
            finish_clip(name, line, raw, t.s, {"ref": c["ref"][0], "speed": kw.get("speed")})
        except Exception as e:
            record_skip(name, line, repr(e)[:300])


if __name__ == "__main__":
    main(sys.argv[1])
