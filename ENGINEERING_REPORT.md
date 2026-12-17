# FHEMT Video Factory: Script Batch, Engineering Report

**Date:** 2026-12-17 · **Repos:** `Broeshasha/fhemt-video-factory` (code, `main` @ 376bc13) and `kampuslink-content` (output, `video_scripts/`)

## 1. Summary

- **1,190 of 1,190 video scripts are done.** Every one passes the automated validator with 0 hard fails.
- **1,100 came from the Anthropic API**, via `claude-sonnet-5-5` and the Message Batches API. They cost **$96.37**, out of a $99.36 credit; about $2.99 is left.
- **90 were written in a Claude Code session with no API cost.** These are the 43 jobs the credit did not reach and the 47 that failed twice. They went through the same `validate.py`, and every one was re-validated independently afterwards.
- **Every script is Modern Standard Arabic with an English line beside it**, so the founder can review it.
  - Voice lines have 100% tashkeel, ready for the SILMA TTS.
  - Every scene uses one template from a fixed style menu, with typed params.
  - Every script cites source ids in the read-only content repo.
- **Prompt caching worked:** 14.30 M tokens were read from cache against 39 K written. The pilot read 0.

## 2. What was produced

| Type | Count | Target length | Estimated voice length (min / median / max) |
|---|---|---|---|
| Chapter in 2 minutes | 99 | 60–120 s | 53 / 63 / 93 s |
| Key idea | 764 | 60–90 s | 47 / 61 / 81 s |
| Common mistake | 297 | 30–45 s | 24 / 30 / 42 s |
| Marketing: Quiz / Text-message / Wrong-vs-Right / Bac Paper | 8 / 8 / 7 / 7 | 15–45 s | 24 / 31 / 40 s |

**By subject:**

| Subject | Scripts |
|---|---|
| Maths | 339 |
| Philosophy | 178 |
| SVT | 165 |
| Arabic | 137 |
| History-Geo | 120 |
| Technology | 117 |
| Physics | 75 |
| Chemistry | 59 |

- **Modules covered:** 3001–3006, 3008, 3011, 3013–3020.
- **Left out on purpose:** 3007 English and 3009 French.
- **Module 3012** has no folder of its own. Its brain batches are shared with other modules, so its videos are filed under the first module and listed in each job's `also_modules`.

**Output layout** (`C:\kampuslink-content\video_scripts\`):

```
<module>/<job_id>.json      one script (job, model, attempt, script, checks, usage, cost_usd)
<module>/REVIEW.md          Arabic | English side by side, with warnings under each script
marketing/                  the 30 marketing scripts plus REVIEW.md
MORNING_REPORT.md           run summary
STYLE_MENU.md, style_menu.json, PRONUNCIATION.md, README.md
```

**Script JSON** (`script` key):
- `title`, `skin`, `styles`, `hook`
- `scenes[]`: each is `{template, params[{name,value}], voice_ar, voice_en, caption_ar…}`
- `end_card`, `source_ids`, `math_checks`, `not_sourced`

**Scenes:** 9,467 in total, 3 to 14 per script, using 21 of the 23 templates. Skins are almost evenly split (297–298 each across the 4 skins).

## 3. Pipeline

The steps below are in `C:\fhemt-video-factory\scripts\`.

1. **`plan_full.py`: builds the job list.**
   - It writes `full/full_plan.json` (1,190 jobs) and one source pack per job in `full/packs/<id>.json`.
   - Job order follows `MODULE_ORDER`. Within each module: chapter, then key ideas (most often tested at the bac first), then common mistakes. The 30 marketing jobs come after all modules.
   - Mistakes: 3 per chapter, ranked by how many quiz options are built on them.
   - Styles: the opening style differs from the previous job's, and skins rotate.
   - It de-dupes job ids. One skill (KEY-3011-S-IMM-06) is shared by two chapters; the first is kept.
2. **`menu.py` + `style_menu.json`: the scene menu.**
   - 9 styles plus universal scenes (intro_sting, end_card, labelled_diagram), 23 templates in all, and 4 skins.
   - Each template has typed params: `text_ar`, `mixed`, `math` (LaTeX), `enum`, `number`, `int`, `figure`, `list_*:n-m`, `substring_of:`, `item_of:`.
   - `menu.py` writes `STYLE_MENU.md` and the menu text that goes into the prompt.
3. **`gen_full.py`: builds each request.**
   - System prompt: `script_prompt_v2.md`, with the menu and `PRONUNCIATION.md` inlined. It is about 13 K tokens and cached with a 1 h TTL.
   - User message: the job's pack, plus feedback when the job is re-queued.
   - Output is forced to match a JSON schema (`output_config.format`).
   - `max_tokens`: 64,000 for chapters, 32,000 for everything else.
4. **`batch_run.py`: runs the batch** (commands `check` / `run` / `all`).
   - **CHECK step:** re-runs 2 pilot jobs and must pass both before going on. The jobs are KEY-3004-M-EXP-07 and MKT-BAC30-2021-S2-E2-Q3.
   - **Waves:** at most 250 jobs per wave. Each wave starts with one synchronous streamed warm-up request to write the cache, then sends the rest as one Message Batch.
   - **Validation and re-queue:** each result goes through `validate.py`. A failed job is re-queued once, with its fail list as feedback.
   - **Money:**
     - spend is computed from the `usage` the API returns, at batch prices
     - the run stops before the next wave when the credit left would fall below `FHEMT_FLOOR` (default $25) plus a $2 safety margin
   - **Saving:**
     - state is kept in `full/state.json`, so the run can resume
     - attempts are saved in `full/attempts/`, scripts that pass in `full/scripts/`
     - the log is `full/run.log`
   - It keeps Windows awake during the run (`SetThreadExecutionState`).
5. **`validate.py`: the checks.** Details in §5.
6. **`report_full.py`: publishes.**
   - Writes the output tree into the content repo and builds MORNING_REPORT.md.
   - Commits **only** the `video_scripts` path, so nothing else in the content repo is touched.
   - Pushes only when the repo is ahead of origin. It runs after every wave; a failed push is retried on the next wave.
7. **`manual.py`: hand-written scripts.**
   - `show <id>` prints the exact user message and earlier failures.
   - `save <path>` validates a hand-written script and stores it with `model = "claude-code (written in session, no API)"` and `cost_usd = 0`.
8. **`run_batch.ps1`: the operator's entry point.**
   - Usage: `-Step check|run|all`, `-Floor <usd>`.
   - Asks for the starting credit, then the API key at a hidden `Read-Host` prompt, and checks the key's prefix and length.
   - Puts the key in the process environment only and removes it when the run ends.

## 4. Model, API and cost

**Model and request settings:**
- Model `claude-sonnet-5-5`, chosen for strong Arabic at Sonnet pricing.
- Adaptive thinking, effort `high`.
- Python SDK `anthropic` 2.21.0.
- Message Batches (50% off).

**Prices used** ($ per MTok, before the batch discount):

| Input | Output | Cache read | Cache write (1 h) |
|---|---|---|---|
| 2 | 10 | 0.10 | 4.00 |

**Token totals for the 1,100 API scripts:**

| Input (uncached) | Cache read | Cache write | Output (most of it thinking) |
|---|---|---|---|
| 4.76 M | 14.30 M | 39 K | 13.70 M |

**Cost by type** (all attempts, re-queues included):

| Type | Attempts | Cost | Average per attempt |
|---|---|---|---|
| Key idea | 932 | $72.17 | $0.077 |
| Mistake | 323 | $12.82 | $0.040 |
| Chapter | 122 | $11.30 | $0.093 |
| Marketing | 1 | $0.07 | none (the other 29 marketing scripts were written in session) |
| **Total** | | **$96.37** | |

- **Output is the main cost.** About 80% of output tokens are thinking; one sample request had 16.5 K thinking tokens out of 20.4 K output.
- **Cheapest lever for a future run:** run effort `medium` on a sample of key ideas and compare quality before switching.

**Run history:**

| Run | Result |
|---|---|
| Pilot | 9 of 10 scripts passed, $0.64. The failed maths chapter was dropped by the founder. |
| Real run 1 ($99.36 credit, floor $25) | CHECK passed both jobs. Stopped at the floor: 820 done, $72.41 spent. |
| Real run 2 (`-Floor 1`) | Reached 1,100 done, $96.37 spent in total, about $2.99 left. 43 jobs not reached, 47 failed twice. |
| Session | Wrote those 90 by hand through `manual.py`. 0 failures on independent re-validation. |

- There were 11 batches in total.
- **Attempts** per saved script: 1,006 passed on the first attempt and 184 on the second.

## 5. Validation (`validate.py`)

**Hard fails** (the job is re-queued, or rejected):
- **Schema and menu:**
  - a template that is not in `style_menu.json`
  - a missing or extra param, or a param of the wrong type, enum or length range
  - styles that do not match the job
- **Maths:** every `math_checks` entry must pass sympy.
  - The parser is restricted: `u` and `v` are functions, `E` is Euler's number, `I` is a plain symbol.
  - **3,706 sympy checks** passed in total.
- **Voice text:**
  - every Arabic word in `voice_ar` must have **100% tashkeel**
  - the voice must be Arabic only
- **Numbers:** every number on screen or in the voice must appear in the source pack.
  - Exception: a number derived by a passing sympy check is allowed with a warning only.
  - Small whitelists: `3` for key ideas, `2` for chapters.
- **Source ids:** must resolve to real items in the pack.
- **Arabic screen text:**
  - Latin or French words are banned. Whitelists allow element symbols, units, maths function names and international abbreviations such as ATP, NADH and IgG.
  - البكالوريا must be spelled one way.
  - Quran brackets are banned.

**Warnings** (reported in REVIEW.md, the job is not re-queued):

| Warning | Count |
|---|---|
| Long text over the param limit, mostly `bac_paper.exam_sheet.header` (288 of them; real exam headers are long) | ~315 |
| Number not in the pack but verified by sympy | ~45 |
| Voice length outside the target ±20% | 1 |

**Testing before the real run:**
- Every planted error was caught.
- A fake-API end-to-end run (check → waves → re-queue → commit → report) completed.
- The PowerShell script passed a parse check.

## 6. Known issues and risks

1. **Data bug in the content repo (not the factory).**
   - Four philosophy misconception entries (MC-PH-T62, T64, T71, T72) contain only the placeholder words `"ar"` / `"en"`.
   - The 4 scripts built on them take the trap from the wrong options of the linked quiz items, and say so in `not_sourced`.
   - **Fix the registry, then regenerate those 4 scripts.**
2. **Scripts run short of their target.**
   - The validator estimates voice length at 2.3 words per second and only warns outside ±20% of the target.
   - 238 key ideas, 118 mistakes and 21 chapters are under the lower bound but inside the 20% margin. "Chapter in 2 minutes" has a median of only 63 s.
   - **Decide** whether this is fine, or tighten the prompt and validator before the next run.
   - The real pace depends on the SILMA voice and should be measured from rendered audio.
3. **Gaps in pronunciation.**
   - 133 scripts list a reading (a unit, a symbol or a term) that is not in `PRONUNCIATION.md`. They are in `not_sourced`.
   - **Harvest these into PRONUNCIATION.md.** A native speaker should review the file before voicing.
4. **`not_sourced` is used a lot.**
   - 903 scripts have notes there, 1,964 notes in total.
   - Most are honest omissions ("left out to keep it short", "the pack doesn't state X, so it isn't said") or pronunciation gaps.
   - In 6 scripts the on-screen "wrong statements" were written by us and are not student quotes; each says so.
   - Worth one skim pass by a reviewer.
5. **Marketing scripts that had to bend.**
   - In MKT-08, Arabic names for ARN and ATP were chosen in-session, because the Latin acronyms are banned on screen and there is no source term.
   - MKT-20 shows the item's title, because the exact bac wording is not in our content.
6. **Mixed authorship.**
   - The 90 hand-written scripts are marked in `model` and pass the same checks. A different author can still change the style.
   - The founder's review should sample them.
7. **The validator is strict, which wasted money.**
   - The 47 double failures were a mix of real errors and the validator being too strict:
     - Latin tokens such as "Ce"
     - sympy symbol handling (`u`, `v`, `E`, `I`)
     - tashkeel on loanwords such as "بي"
     - numbers not in the pack
     - malformed source id fragments
   - Review the rules that are too strict before the next large run.
8. **Not yet tested downstream.**
   - Nothing has been rendered or voiced yet.
   - The `figure` params and labelled diagrams point to SVGs in the content repo. Their `<title>` was checked; the visual layout of each figure was not.
   - The Technology accent colour `#3D5A6C` is provisional.

## 7. Security and data handling

- **The API key:**
  - It is typed at a hidden prompt and kept only in the process environment, which is cleared after the run.
  - It is never printed, logged or written to disk, and the repo has no secrets. `.env` is in `.gitignore`.
  - **Recommended:** rotate the key now that the run is over.
- **The source content** (`v2/out`, `tm/out`) is read-only, and no files there were changed.
- **Content repo commits:** they are limited by pathspec to `video_scripts/`.
- **Rules for minors are written into the prompt:**
  - no guilt, fear or fake urgency
  - no fake people, reviews or numbers
  - the validator blocks numbers that are not in the source pack

## 8. How to operate

```powershell
cd C:\fhemt-video-factory
.\run_batch.ps1 -Step check          # 2 known jobs, about $0.20
.\run_batch.ps1 -Step all -Floor 25  # full run; asks for credit and the hidden key
python scripts\report_full.py        # rebuild REVIEW / MORNING_REPORT and commit + push video_scripts
python scripts\manual.py show <id>   # write a script without the API
python scripts\manual.py save <file> # ...validate it and store it
```

- **To regenerate a subset:** in `full/state.json`, set those jobs back to `pending` (or delete their `full/scripts/<id>.json`), then run with `-Step run`.
- **Resuming:** the run picks up where it stopped. On a re-run, `start_credit` is re-based to the credit you enter.

## 9. Recommended next steps (in order)

1. Fix the 4 placeholder misconceptions in the content repo, then regenerate their 4 scripts. Cost is about $0.20.
2. Have a native speaker review `PRONUNCIATION.md` and add the 133 gaps collected from `not_sourced`.
3. Render and voice a small sample, about one per style. Measure the real words-per-second and decide on the short-length issue.
4. Founder review through REVIEW.md. Sample the 90 session-written scripts and the marketing set first.
5. Before any new large run:
   - loosen the validator's false-positive rules
   - try effort `medium` on a sample
   - add the English and French modules if they are wanted
