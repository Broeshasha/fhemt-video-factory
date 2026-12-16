"""The scene menu: load scripts/style_menu.json, write STYLE_MENU.md, give the prompt text and the template list.

  python scripts/menu.py      -> rewrites STYLE_MENU.md from scripts/style_menu.json
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MENU = json.loads((ROOT / "scripts" / "style_menu.json").read_text(encoding="utf-8"))
STYLES = MENU["styles"]
SKINS = list(MENU["skins"])
TEMPLATES = {f"{s}.{t}": spec for s, st in STYLES.items() for t, spec in st["templates"].items()}

KIND_HELP = {
    "text_ar": "short Arabic text (no Latin words)",
    "mixed": "Arabic text, may contain inline maths / units",
    "math": "one formula in LaTeX (KaTeX subset)",
    "number": "a real number taken from the source pack",
    "int": "layout number (not a fact)",
    "figure": "a figure id from the pack's `figures` list",
}


def kind_help(k):
    if k.startswith("enum:"):
        return "one of: " + ", ".join(k[5:].split("|"))
    if k.startswith("substring_of:"):
        return f"a part copied from `{k.split(':')[1]}`"
    if k.startswith("item_of:"):
        return f"one item copied from `{k.split(':')[1]}`"
    if k.startswith("list_"):
        base, n = k.split(":")
        what = {"list_math": "formulas", "list_mixed": "short lines", "list_text_ar": "short Arabic labels",
                "list_bar": "bars written `label=number` (number from the pack)",
                "list_bubble": "bubbles written `me: text` or `friend: text`"}[base]
        return f"{n} {what}, separated by ` || `"
    return KIND_HELP[k]


def menu_table(compact=False):
    out = []
    for s, st in STYLES.items():
        out.append(f"### {st['name']} (`{s}`)" if not compact else f"- STYLE `{s}` ({st['name']})")
        if not compact:
            out += ["", "| template | what is drawn | params |", "|---|---|---|"]
        for t, spec in st["templates"].items():
            ps = "; ".join(f"`{p}` = {kind_help(k)}" for p, k in spec["params"].items())
            if compact:
                out.append(f"  - `{s}.{t}`: {spec['what']}. Params: {ps}")
            else:
                out.append(f"| `{s}.{t}` | {spec['what']} | {ps} |")
        if not compact:
            out.append("")
    return "\n".join(out)


def prompt_text():
    lim = MENU["limits"]
    return "\n".join([
        "SKINS: " + "; ".join(f"`{k}` = {v}" for k, v in MENU["skins"].items()),
        f"Subject colour = accent only. Amber spark {MENU['spark']} = the one key point of a scene.",
        "TEMPLATES (template id = `style.template`):", menu_table(compact=True),
        "RULES: " + " ".join(MENU["rules"]),
        f"TEXT LIMITS: text_ar <= {lim['text_ar_chars']} characters, mixed <= {lim['mixed_chars']} "
        f"(exam_sheet.question and countdown.question <= {lim['question_chars']}), each list item <= "
        f"{lim['list_item_chars']}, caption_ar <= {lim['caption_ar_words']} words, voice_ar <= "
        f"{lim['voice_words_per_line']} words per scene.",
    ])


def write_md():
    lim = MENU["limits"]
    md = ["# STYLE MENU — the fixed scene templates of the Fhemt video factory", "",
          "Every scene in every script uses **exactly one template + its parameters** from this menu. "
          "No free-form visuals: a renderer can draw every scene automatically from the template id and the params.",
          "Machine copy: `scripts/style_menu.json` (this file is generated from it by `python scripts/menu.py`).", "",
          "## Skins (background look of a whole video)", "",
          *[f"- `{k}` — {v}" for k, v in MENU["skins"].items()], "",
          "## Colours", "",
          f"- Subject colour = **accent only** (secondary lines, labels, small shapes): "
          + ", ".join(f"{k} `{v}`" for k, v in MENU["subject_accent"].items())
          + " (tech colour is provisional: the art STYLE_GUIDE has no tech colour yet).",
          f"- Amber spark `{MENU['spark']}` = Fhemt signature: ONE key point per scene.", "",
          "## Templates", "", menu_table(), "",
          "## Parameter kinds", "",
          *[f"- `{k}`: {v}" for k, v in KIND_HELP.items()],
          "- `enum:a|b`: one of the listed values · `substring_of:p`: copied from param p · `item_of:p`: one item of list p",
          "- `list_*:n-m`: n to m items separated by ` || ` (bars: `label=number`; chat bubbles: `me: text` / `friend: text`)", "",
          "## Variety rules", "", *[f"- {r}" for r in MENU["rules"]],
          "- Each video uses 2-3 styles (+ universal). The job plan (`full/full_plan.json`) assigns the styles, the opening "
          "style and the skin of every video so that two videos in a row never share a skin or an opening style.", "",
          "## Text limits (short scene text)", "",
          f"- text_ar ≤ {lim['text_ar_chars']} characters · mixed ≤ {lim['mixed_chars']} · exam question / quiz question "
          f"≤ {lim['question_chars']} · list item ≤ {lim['list_item_chars']}",
          f"- caption_ar ≤ {lim['caption_ar_words']} words · voice line ≤ {lim['voice_words_per_line']} words per scene",
          "- Arabic screen text: no French or English words. Allowed Latin: maths letters and functions, units, "
          "chemical formulas, and «Fhemt / Google Play» on the end card only.", ""]
    (ROOT / "STYLE_MENU.md").write_text("\n".join(md), encoding="utf-8")
    print("STYLE_MENU.md written:", len(TEMPLATES), "templates in", len(STYLES), "groups,", len(SKINS), "skins")


if __name__ == "__main__":
    write_md()
