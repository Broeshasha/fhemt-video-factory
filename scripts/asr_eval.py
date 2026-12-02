"""Automatic listening: transcribe every clip with Whisper and compare with the text we asked for.

Usage: python scripts/asr_eval.py <clips_root>
<clips_root> contains one folder per model with <line_id>.wav and metrics.jsonl.
Writes <clips_root>/asr.jsonl
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

from faster_whisper import WhisperModel
import jiwer

ROOT = Path(__file__).resolve().parent.parent
LINES = {l["id"]: l for l in json.loads((ROOT / "lines" / "lines.json").read_text(encoding="utf-8"))["lines"]}
WHISPER_LANG = {"ar": "ar", "dz": "ar", "fr": "fr", "en": "en"}

AR_DIAC = re.compile(r"[ؐ-ًؚ-ٰٟۖ-ۭـ]")


def norm(text, lang):
    t = unicodedata.normalize("NFC", text).lower()
    if lang in ("ar", "dz"):
        t = AR_DIAC.sub("", t)
        t = re.sub("[إأآٱ]", "ا", t)
        t = t.replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي")
        # Whisper writes maths letters in Latin script inside Arabic: map them to how we wrote them
        t = re.sub(r"(?<![a-z])ab(?![a-z])", "ا بي", t)
        t = re.sub(r"(?<![a-z])a(?![a-z])", "ا", t)
        t = re.sub(r"(?<![a-z])b(?![a-z])", "بي", t)
        t = re.sub(r"(?<![a-z])n(?![a-z])", "ان", t)
    t = t.replace("’", "'")
    t = re.sub(r"[^\w\s'%]", " ", t)
    t = t.replace("%", " % ")
    return re.sub(r"\s+", " ", t).strip()


def compare(ref, hyp):
    out = jiwer.process_words(ref, hyp)
    wrong = []
    for chunk in out.alignments[0]:
        if chunk.type == "equal":
            continue
        r = " ".join(out.references[0][chunk.ref_start_idx:chunk.ref_end_idx])
        h = " ".join(out.hypotheses[0][chunk.hyp_start_idx:chunk.hyp_end_idx])
        wrong.append(f"{r or '∅'} → {h or '∅'}")
    return out.wer, wrong


def main(clips_root):
    root = Path(clips_root)
    model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
    results = []
    for wav in sorted(root.glob("*/*.wav")):
        line = LINES.get(wav.stem)
        if not line:
            continue
        lang = line["lang"]
        segs, _ = model.transcribe(str(wav), language=WHISPER_LANG[lang], beam_size=5,
                                   vad_filter=False, condition_on_previous_text=False)
        hyp_raw = " ".join(s.text.strip() for s in segs)
        hyp = norm(hyp_raw, lang)
        best = None
        for ref_raw in {line["spoken"], line.get("asr_ref", line["spoken"])}:
            wer, wrong = compare(norm(ref_raw, lang), hyp)
            if best is None or wer < best[0]:
                best = (wer, wrong)
        rec = {"model": wav.parent.name, "id": wav.stem, "lang": lang, "style": line["style"],
               "wer": round(best[0], 3), "wrong_words": best[1], "heard": hyp_raw}
        results.append(rec)
        print(f"{rec['model']:>14} {rec['id']:<16} WER {rec['wer']:.2f}  {'; '.join(best[1][:6])}", flush=True)
    with open(root / "asr.jsonl", "w", encoding="utf-8") as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
