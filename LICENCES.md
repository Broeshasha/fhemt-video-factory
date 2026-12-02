# LICENCES — what we use, under which licence (checked 2026-12-02)

Rule: free, open, commercial use allowed. Unclear or non-commercial → skipped.
Checked by reading the live GitHub / Hugging Face / PyPI pages on 2026-12-02.

## Voice models

| Model | Code licence | Weights licence | Commercial? | Used? | Languages tested |
|---|---|---|---|---|---|
| Chatterbox Multilingual **V3** (Resemble AI) — github.com/resemble-ai/chatterbox, huggingface.co/ResembleAI/chatterbox | MIT | MIT (HF card "Licensed under MIT") | Yes | **Yes** | ar, fr, en |
| SILMA TTS — github.com/silma-ai/silma-tts, huggingface.co/silma-ai/silma-tts | MIT (LICENSE file, README "Code: MIT") | Apache-2.0 (README "Model Weights: Apache-2.0", HF `license: apache-2.0`) | Yes ("research and commercial use") | **Yes** | ar, en |
| Habibi-TTS **Specialized/MSA** — huggingface.co/SWivid/Habibi-TTS | MIT | Apache-2.0 (card: "All the rest (ALG, EGY, IRQ, MAR, MSA) are released under Apache 2.0 license") | Yes | **Yes** | ar |
| Habibi-TTS **Specialized/ALG** | MIT | Apache-2.0 (same sentence) | Yes | **Yes** | Darija (dz) |
| Habibi-TTS Unified / SAU / UAE | MIT | CC-BY-NC-SA-4.0 ("restricted by SADA and Mixat") | **No** | **Skipped** — non-commercial | — |
| KasbahTTS-V0 — huggingface.co/Voice213/KasbahTTS-V0 | — | MIT (card: "Fully open weights under MIT license") | Yes (see note) | **Yes** | Darija (dz) |
| Piper engine — github.com/OHF-Voice/piper1-gpl | **GPL-3.0** (the old MIT repo rhasspy/piper is archived) | per voice, see below | Engine: we only run it as a tool in CI; GPL does not cover the audio it makes | **Yes, baseline only** | ar, fr, en |

### Notes
- **Chatterbox:** the project is "retired research, no longer maintained" since August 2026 (README). Code stays public under MIT.
  Every Chatterbox output carries an inaudible Perth watermark (it cannot be switched off). That is allowed, just good to know.
- **Habibi:** the repo-level tag on Hugging Face says `cc-by-nc-sa-4.0`, but the model card and GitHub README split it per model:
  only Unified/SAU/UAE are non-commercial. Our scripts load only the `Specialized/MSA` and `Specialized/ALG` files.
- **KasbahTTS base model:** the card only says "fine-tuned from Habibi-TTS" (it does not say which one). We checked the files:
  its `vocab.txt` is byte-identical to `Specialized/ALG/vocab.txt` (not to Unified's, which has extra dialect tokens), and its
  weights file has exactly the size and layout of `Specialized/ALG/model_100000.safetensors`. So it is almost certainly
  fine-tuned from **Specialized/ALG (Apache-2.0)** → allowed. This is our deduction from the files, not a statement by the authors.
  Kasbah has no LICENSE file and does not say what data it was trained on → **before any real use, ask the authors in writing.**
  Apache-2.0 of the base still needs the attribution kept.
- **SILMA:** one README line says "Apache 2.0" for everything; the LICENSE file and pyproject say MIT for code. Both allow commercial use.

### Piper voices (each voice has its own dataset licence; "Piper grants no license over voice models")
| Voice | Licence (from its MODEL_CARD) | Used? |
|---|---|---|
| ar_JO-clartts-medium | CC BY 4.0 (ClArTTS dataset), base model rdh (CC0) — needs attribution | **Yes** |
| ar_JO-kareem-medium | "See URL", fine-tuned from en_US lessac (research-only) | **Skipped** — unclear / non-commercial chain |
| fr_FR-siwis-medium | CC BY 4.0 (SIWIS) + base hifi_tts_92 CC BY 4.0 — needs attribution | **Yes** |
| fr_FR-tom-medium | AGPLv3 | Skipped |
| en_US-ljspeech-high | Public domain (LJ Speech), trained from scratch | **Yes** |
| en_US-lessac-*, ryan, amy, hfc_* | research-only / no licence / NC | Skipped |

### Speech recognition (automatic listening)
| Tool | Licence |
|---|---|
| faster-whisper (SYSTRAN) | MIT |
| Whisper large-v3-turbo weights (openai / mobiuslabsgmbh CT2 conversion) | MIT |
| jiwer (word error rate) | Apache-2.0 |

## Reference clips (for the voice-copy models)

| Clip | Used by | Source | Licence / status |
|---|---|---|---|
| `silma-ref-voice-commercial.wav` | SILMA | bundled in the silma-tts package (`infer/ref_audio_samples/`) | SILMA README: "For commercial use cases, you may use 'silma-ref-voice-commercial.wav'". Transcript not published; SILMA transcribes it itself. |
| `ar.ref.24k.wav` | **not used** | bundled in silma-tts | README: "Do not use commercially — for demonstration purposes only" |
| `assets/MSA.mp3` | Habibi MSA | bundled in the habibi-tts package | **Bake-off test only.** Origin per Habibi assets README: a voice from the ElevenLabs voice library; no licence stated. Must NOT be used in published videos. |
| `assets/ALG.wav` | Habibi ALG, Kasbah | bundled in the habibi-tts package (from the Habibi benchmark dataset, Apache-2.0) | **Bake-off test only.** Its segment id looks like it was cut from a YouTube video, so the rights of the speaker are unclear. Must NOT be used in published videos. |
| Kasbah `media/*.wav/mp3` | **not used** | KasbahTTS repo | no transcript, no licence |

These demo clips are used only because the job allows "the models' own bundled demo voices" for this test.
For the real videos we will record one Algerian voice **with written permission** and use only that.

## Our own text
All test lines (`lines/lines.json`) are written by us from the reviewed Fhemt lessons (file:line in each line's `source`).
