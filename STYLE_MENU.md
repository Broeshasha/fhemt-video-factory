# STYLE MENU — the fixed scene templates of the Fhemt video factory

Every scene in every script uses **exactly one template + its parameters** from this menu. No free-form visuals: a renderer can draw every scene automatically from the template id and the params.
Machine copy: `scripts/style_menu.json` (this file is generated from it by `python scripts/menu.py`).

## Skins (background look of a whole video)

- `dark_board` — near-black board (#14161C), white chalk-like strokes, subject colour for secondary lines
- `light_paper` — off-white paper (#F7F4EC), dark ink (#1D1D1F), subject colour for secondary lines
- `soft_gradient` — soft vertical gradient from the subject DARK tone to the subject BASE tone, white shapes
- `chalkboard` — green-grey chalkboard (#2E3B36), white chalk strokes with a slight texture

## Colours

- Subject colour = **accent only** (secondary lines, labels, small shapes): math `#2F4FA8`, phy `#5B3FA0`, chem `#A0562A`, svt `#1E7A5C`, hg `#8A5A1F`, philo `#6B3E7E`, ar `#A3245E`, tech `#3D5A6C` (tech colour is provisional: the art STYLE_GUIDE has no tech colour yet).
- Amber spark `#FFB703` = Fhemt signature: ONE key point per scene.

## Templates

### Math Motion (`math_motion`)

| template | what is drawn | params |
|---|---|---|
| `math_motion.equation_morph` | formula A smoothly morphs into formula B; the changed part glows amber | `from` = one formula in LaTeX (KaTeX subset); `to` = one formula in LaTeX (KaTeX subset); `accent` = one formula in LaTeX (KaTeX subset) |
| `math_motion.term_slide` | one term slides across the equals sign (or up/down) and lands in the result | `expr` = one formula in LaTeX (KaTeX subset); `term` = one formula in LaTeX (KaTeX subset); `direction` = one of: left, right, up, down; `result` = one formula in LaTeX (KaTeX subset) |
| `math_motion.term_cancel` | terms are struck through and vanish; the simplified result stays | `expr` = one formula in LaTeX (KaTeX subset); `cancel` = 1-3 formulas, separated by ` || `; `result` = one formula in LaTeX (KaTeX subset) |
| `math_motion.graph_draw` | axes appear, the curve draws itself left to right; amber spark on the key point | `curve` = one formula in LaTeX (KaTeX subset); `x_min` = layout number (not a fact); `x_max` = layout number (not a fact); `marks` = 0-3 short lines, separated by ` || `; `accent` = Arabic text, may contain inline maths / units |

### Whiteboard (`whiteboard`)

| template | what is drawn | params |
|---|---|---|
| `whiteboard.diagram_draw` | a diagram from our art library draws itself stroke by stroke | `figure` = a figure id from the pack's `figures` list; `caption` = short Arabic text (no Latin words) |
| `whiteboard.marker_highlight` | a written line; a marker underlines / circles / boxes one part | `text` = Arabic text, may contain inline maths / units; `highlight` = a part copied from `text`; `mark` = one of: underline, circle, box |

### Notebook (`notebook`)

| template | what is drawn | params |
|---|---|---|
| `notebook.handwritten_note` | lines appear in handwriting on a squared notebook page, one by one | `lines` = 1-4 short lines, separated by ` || ` |
| `notebook.sticky_note` | a sticky note slaps onto the page with one short reminder | `text` = Arabic text, may contain inline maths / units; `color` = one of: amber, soft |
| `notebook.highlighter` | a highlighter stroke passes over the key part of a written line | `text` = Arabic text, may contain inline maths / units; `highlight` = a part copied from `text` |

### Wrong vs Right (`wrong_right`)

| template | what is drawn | params |
|---|---|---|
| `wrong_right.split` | split screen: left = wrong (red cross-out on the faulty part), right = right (amber on the fix) | `wrong` = Arabic text, may contain inline maths / units; `right` = Arabic text, may contain inline maths / units; `cross_out` = a part copied from `wrong`; `fix` = a part copied from `right` |

### Bac Paper (`bac_paper`)

| template | what is drawn | params |
|---|---|---|
| `bac_paper.exam_sheet` | a clean exam sheet slides in: header line + the real question text | `header` = short Arabic text (no Latin words); `question` = Arabic text, may contain inline maths / units |
| `bac_paper.marker_circle` | a marker circles the key words of the question | `text` = Arabic text, may contain inline maths / units; `circle` = a part copied from `text` |
| `bac_paper.marks` | the points of this part appear in the margin, as on the official grid | `part` = short Arabic text (no Latin words); `points` = a real number taken from the source pack |

### Big Numbers (`big_numbers`)

| template | what is drawn | params |
|---|---|---|
| `big_numbers.count_up` | a big number counts up from 0 to the value; label below | `value` = a real number taken from the source pack; `label` = short Arabic text (no Latin words) |
| `big_numbers.growing_bars` | 2-5 bars grow to their values, labels under each bar | `bars` = 2-5 bars written `label=number` (number from the pack), separated by ` || ` |
| `big_numbers.pop_icons` | a row of icons pops in one by one (layout only, not a statistic) | `icon` = one of: check, cross, question, book, clock, star, bulb, pencil; `count` = layout number (not a fact); `label` = short Arabic text (no Latin words) |

### Quiz Countdown (`quiz`)

| template | what is drawn | params |
|---|---|---|
| `quiz.countdown` | question + 3 options, a 5-second ring timer runs down | `question` = Arabic text, may contain inline maths / units; `option_a` = Arabic text, may contain inline maths / units; `option_b` = Arabic text, may contain inline maths / units; `option_c` = Arabic text, may contain inline maths / units; `correct` = one of: a, b, c; `timer_s` = one of: 5 |
| `quiz.reveal` | the right option turns amber, the others fade; one short reason | `correct` = one of: a, b, c; `why` = Arabic text, may contain inline maths / units |

### Text-message / POV (`chat`)

| template | what is drawn | params |
|---|---|---|
| `chat.chat` | phone chat bubbles appear one by one; 'me' on the right, an unnamed 'friend' on the left (no names, no photos, no reviews) | `pov` = short Arabic text (no Latin words); `bubbles` = 2-5 bubbles written `me: text` or `friend: text`, separated by ` || ` |

### Kinetic Text (`kinetic`)

| template | what is drawn | params |
|---|---|---|
| `kinetic.words` | bold words land in rhythm with the voice; one word in amber | `words` = 1-6 short lines, separated by ` || `; `accent` = one item copied from `words`; `rhythm` = one of: slow, medium, fast |

### Universal (`universal`)

| template | what is drawn | params |
|---|---|---|
| `universal.intro_sting` | 1-second Fhemt sting: subject colour sweep, amber spark, chapter title | `subject` = one of: math, phy, chem, svt, hg, philo, ar, tech; `title` = short Arabic text (no Latin words) |
| `universal.end_card` | closing card: Fhemt logo, amber spark; cta decides the line under it | `cta` = one of: try_3_questions, google_play, follow; `line` = short Arabic text (no Latin words) |
| `universal.labelled_diagram` | a diagram from our art library with 1-5 Arabic labels pointing at parts; one label amber | `figure` = a figure id from the pack's `figures` list; `labels` = 1-5 short Arabic labels, separated by ` || `; `accent_label` = one item copied from `labels` |


## Parameter kinds

- `text_ar`: short Arabic text (no Latin words)
- `mixed`: Arabic text, may contain inline maths / units
- `math`: one formula in LaTeX (KaTeX subset)
- `number`: a real number taken from the source pack
- `int`: layout number (not a fact)
- `figure`: a figure id from the pack's `figures` list
- `enum:a|b`: one of the listed values · `substring_of:p`: copied from param p · `item_of:p`: one item of list p
- `list_*:n-m`: n to m items separated by ` || ` (bars: `label=number`; chat bubbles: `me: text` / `friend: text`)

## Variety rules

- Every scene (hook, scenes, end card) uses exactly one template from this menu, with all its params and no others.
- A script uses ONLY the styles assigned to its job (2 or 3 of them) plus the universal templates.
- The hook uses the job's FIRST style (the opening style). The end card always uses universal.end_card.
- Consecutive videos never share the same skin or the same opening style (the job plan assigns them).
- Inside one video, no two scenes in a row use the same template.
- Subject colour = accent only (secondary lines, labels). The amber spark #FFB703 marks ONE key point per scene.
- Marketing videos rotate their opening style: Quiz -> Text-message -> Wrong vs Right -> Bac Paper.
- Each video uses 2-3 styles (+ universal). The job plan (`full/full_plan.json`) assigns the styles, the opening style and the skin of every video so that two videos in a row never share a skin or an opening style.

## Text limits (short scene text)

- text_ar ≤ 40 characters · mixed ≤ 90 · exam question / quiz question ≤ 180 · list item ≤ 40
- caption_ar ≤ 7 words · voice line ≤ 20 words per scene
- Arabic screen text: no French or English words. Allowed Latin: maths letters and functions, units, chemical formulas, and «Fhemt / Google Play» on the end card only.
