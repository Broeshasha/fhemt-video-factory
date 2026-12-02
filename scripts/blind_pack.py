"""Make blind listening files, the secret key and the results table.

Usage: python scripts/blind_pack.py <clips_root> <out_dir>
Creates:
  <out_dir>/listen/<lang>_<style>_<letter>.mp3 + LISTENING_SHEET.md   (no model names)
  <out_dir>/key/KEY.md                                                  (letter -> model; open after listening)
  <out_dir>/report/RESULTS.md, results.json                             (model x language x style table)
"""
import json
import random
import shutil
import string
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINES = {l["id"]: l for l in json.loads((ROOT / "lines" / "lines.json").read_text(encoding="utf-8"))["lines"]}
LANG_NAME = {"ar": "Arabic (Fusha)", "dz": "Algerian Darija", "fr": "French", "en": "English"}


def read_jsonl(p):
    if not p.exists():
        return []
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]


def main(clips_root, out_dir):
    clips, out = Path(clips_root), Path(out_dir)
    listen, key, report = out / "listen", out / "key", out / "report"
    for d in (listen, key, report):
        d.mkdir(parents=True, exist_ok=True)

    metrics = {}
    failures = []
    for mfile in clips.glob("*/metrics.jsonl"):
        for r in read_jsonl(mfile):
            if "error" in r:
                failures.append(r)
            else:
                metrics[(r["model"], r["id"])] = r
    asr = {(r["model"], r["id"]): r for r in read_jsonl(clips / "asr.jsonl")}

    groups = defaultdict(list)
    for (model, lid) in metrics:
        if (clips / model / f"{lid}.mp3").exists():
            groups[lid].append(model)

    rng = random.SystemRandom()
    key_rows, sheet_rows = [], []
    for lid in sorted(groups):
        models = groups[lid][:]
        rng.shuffle(models)
        line = LINES[lid]
        for letter, model in zip(string.ascii_uppercase, models):
            name = f"{line['lang']}_{line['style']}_{letter}.mp3"
            shutil.copy(clips / model / f"{lid}.mp3", listen / name)
            key_rows.append(f"| {name} | {model} |")
            sheet_rows.append(f"| {name} | {LANG_NAME[line['lang']]} | {line['style']} | {line['topic']} | | |")

    (key / "KEY.md").write_text(
        "# KEY — open ONLY after you have listened and filled your sheet\n\n"
        "| File | Model |\n|---|---|\n" + "\n".join(key_rows) + "\n", encoding="utf-8")

    (listen / "LISTENING_SHEET.md").write_text(
        "# Listening sheet (blind)\n\n"
        "Listen to all letters of one group (same language + style) one after the other.\n"
        "Give each file a score 1-5 for 'sounds human?' and note anything wrong.\n"
        "Do not open KEY.md until you are done.\n\n"
        "| File | Language | Style | Topic | Sounds human? (1-5) | Notes |\n|---|---|---|---|---|---|\n"
        + "\n".join(sheet_rows) + "\n", encoding="utf-8")

    rows, table = [], []
    for (model, lid), m in sorted(metrics.items()):
        a = asr.get((model, lid), {})
        rec = {**m, "wer": a.get("wer"), "wrong_words": a.get("wrong_words", []), "heard": a.get("heard")}
        rows.append(rec)
        wer = "n/a" if rec["wer"] is None else f"{rec['wer']:.2f}"
        wrong = "; ".join(rec["wrong_words"][:8]) or "none"
        table.append(f"| {model} | {LANG_NAME[m['lang']]} | {m['style']} | {wer} | {wrong} | "
                     f"{m['render_s']} | {m['audio_s']} | {m['mp3_kb']} | |")
    fail_txt = "\n".join(f"- {f['model']} / {f['id']}: {f['error']}" for f in failures) or "- none"
    (report / "results.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    (report / "RESULTS.md").write_text(
        "# Voice bake-off results\n\n"
        "WER = word error rate from automatic listening (Whisper large-v3-turbo). 0.00 = every word heard right.\n"
        "Wrong words are shown as `asked → heard`. Render time is on a free 4-core CPU runner.\n\n"
        "| Model | Language | Style | WER | Wrong words | Render s | Audio s | MP3 KB | Sounds human? |\n"
        "|---|---|---|---|---|---|---|---|---|\n" + "\n".join(table) +
        "\n\n## Clips that failed\n" + fail_txt + "\n", encoding="utf-8")
    print(f"{len(rows)} clips, {len(failures)} failures, {len(groups)} groups")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
