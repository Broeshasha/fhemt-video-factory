# Fhemt video factory

Step 1: **voice bake-off** — find the most human-sounding free voice for Fhemt lesson videos
(Arabic Fusha + one Darija line, French, English; 3 styles: emotional, simple, storytelling).

Everything heavy runs on GitHub Actions (free CPU runners), never on the laptop.

| File | What it is |
|---|---|
| `lines/lines.json` | the test lines: `on_screen` text + `spoken` text, with the lesson source |
| `PRONUNCIATION.md` | how symbols, letters, units are read aloud in Algerian classes |
| `LICENCES.md` | licence of every model, voice and reference clip, and what was skipped |
| `models/*.py` | one script per voice model |
| `scripts/asr_eval.py` | automatic listening (Whisper) → word error rate + wrong words |
| `scripts/blind_pack.py` | blind MP3 names, KEY.md, results table |
| `.github/workflows/bakeoff.yml` | the run (Actions tab → "Voice bake-off" → "Run workflow") |

No keys, no paid APIs.
