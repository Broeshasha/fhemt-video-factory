"""Validate one generated script against the menu, its source pack and the founder's rules. No API key needed.

FAIL (the script is re-queued once, then reported as failed):
  template  every line uses a menu template of its assigned styles, with exactly its params and valid values;
            hook = opening style; end card = universal.end_card with the right cta; skin = assigned; >= 2 styles used
  sympy     every math_check passes
  tashkeel  100 % of the Arabic words of every voice line carry harakat; voice lines are Arabic-only
  numbers   every number on screen / in captions / in the English lines is in the source pack (or is a result that a
            passing sympy check verifies -> warning only)
  ids       every source id exists in the pack
  french    no French / English words in Arabic screen text
  spelling  «البكالوريا» spelled one way; no Quran brackets
WARN (reported, not re-queued): text too long, length outside the target, same template twice in a row.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_scripts import check_one, norm_nums, HARAKAT, AR_WORD  # noqa: E402
from menu import MENU, TEMPLATES  # noqa: E402

WPS = 2.3
LIM = MENU["limits"]
SEP = " || "
ELEMENTS = set("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr "
               "Rb Sr Ag Cd Sn Sb I Xe Cs Ba Pt Au Hg Pb Bi Po Rn Ra Th U Pu".split())
LATIN_OK = set("ln log exp lim sin cos tan max min sup inf det arg mod Re Im pH pKa pKe Ka Ke Ki "
               "mol mmol mL dL cm mm km mg kg ms min kJ kW mV mA Ohm Hz kHz Bq MeV keV eV kN daN Pa MPa kPa bar "
               "µF nF mF mH rad nm µm µs ns".split()) | set(
    # international science abbreviations (same in English and French, used in Arabic textbooks)
    "ATP ADP AMP NAD NADH NADP NADPH FAD FADH GTP RuBP Rubisco HLA IgG IgM IgA IgE IgD IPE HEA HEB UPN".split())
FRENCH_SHORT = {"de", "la", "le", "et", "en", "un", "du", "au", "on", "il", "ou", "se", "ce", "sa", "ne", "si", "es"}
ACRONYMS_BANNED = {"ADN", "ARN", "ARNm", "ARNt", "PGCD", "PPCM", "QCM", "BAC", "Bac", "SVT", "TP", "TD", "SE", "TM",
                   "GE", "ST", "DNA", "RNA", "mRNA", "tRNA"}
BRAND = {"Fhemt", "Google", "Play"}
TEXT_KINDS = ("text_ar", "mixed")
ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
BAC_ROOT = re.compile(r"[^\s،.؟!:«»()]*(?:كالوري|كلوري|كالور)[^\s،.؟!:«»()]*")
BAC_SHORT = re.compile(r"^(?:و|ف|ب|ل)?(?:ال|لل)?باك$")


def strip_harakat(s):
    return HARAKAT.sub("", s).replace("ـ", "")


def is_chem(tok):
    parts = re.findall(r"[A-Z][a-z]?", tok)
    return "".join(parts) == tok and all(p in ELEMENTS for p in parts)


def latin_problems(text, brand_ok=False):
    bad = []
    t = re.sub(r"\\[A-Za-z]+", " ", text)  # LaTeX commands are not words
    for tok in re.findall(r"[A-Za-zÀ-ÿµ]+", t):
        if tok in ACRONYMS_BANNED or tok.lower() in FRENCH_SHORT:
            bad.append(tok)
        elif len(tok) <= 2 or tok in LATIN_OK or is_chem(tok) or (brand_ok and tok in BRAND):
            continue
        else:
            bad.append(tok)
    return bad


def spelling_problems(text):
    bad = []
    plain = strip_harakat(text)
    for tok in BAC_ROOT.findall(plain):
        if "بكالوريا" not in tok or "باكالوريا" in tok:
            bad.append(tok)
    for tok in re.findall(r"[ء-ي]+", plain):
        if BAC_SHORT.match(tok):
            bad.append(tok)
    if "﴿" in text or "﴾" in text:
        bad.append("Quran brackets")
    return bad


def pack_index(pack):
    txt = json.dumps(pack, ensure_ascii=False)
    ids = set(re.findall(r'"source_id": "([^"]+)"', txt)) | set(re.findall(r'"figure_id": "([^"]+)"', txt))
    figs = set(re.findall(r'"figure_id": "([^"]+)"', txt))
    return norm_nums(txt), ids, figs


def lines_of(script):
    return [("hook", script["hook"])] + [(f"scene {i}", s) for i, s in enumerate(script["scenes"], 1)] + \
           [("end card", script["end_card"])]


def expected_cta(kind):
    return "try_3_questions" if kind == "key_idea" else "google_play" if kind.startswith("mkt_") else "follow"


def check_params(name, ln, pack_nums, figs, fails, warns, numbers_seen):
    tid = ln["template"]
    spec = TEMPLATES[tid]["params"]
    got = {}
    for p in ln["params"]:
        if p["name"] in got:
            fails.append(f"template: {name} {tid} param '{p['name']}' twice")
        got[p["name"]] = (p["value"] or "").strip()
    for p in spec:
        if p not in got:
            fails.append(f"template: {name} {tid} missing param '{p}'")
    for p in got:
        if p not in spec:
            fails.append(f"template: {name} {tid} unknown param '{p}'")
    brand = tid == "universal.end_card"
    for p, kind in spec.items():
        if p not in got:
            continue
        v = got[p]
        where = f"{name} {tid}.{p}"
        if kind.startswith("enum:"):
            if v not in kind[5:].split("|"):
                fails.append(f"template: {where} = '{v}' not in {kind[5:]}")
            continue
        if kind == "int":
            if not re.fullmatch(r"-?\d+", v):
                fails.append(f"template: {where} = '{v}' is not an integer")
            continue
        if kind == "figure":
            if v not in figs:
                fails.append(f"template: {where} = '{v}' is not a figure of the pack")
            continue
        if kind == "number":
            n = norm_nums(v)
            if not n or len(re.sub(r"[\d.,\s]", "", v)) > 0:
                fails.append(f"template: {where} = '{v}' is not a number")
            numbers_seen += [(where, x) for x in n]
            continue
        if kind.startswith("substring_of:"):
            src = got.get(kind.split(":")[1], "")
            if not v or v not in src:
                fails.append(f"template: {where} = '{v}' is not a part of {kind.split(':')[1]}")
            continue
        if kind.startswith("item_of:"):
            items = [x.strip() for x in got.get(kind.split(":")[1], "").split("||")]
            if v not in items:
                fails.append(f"template: {where} = '{v}' is not an item of {kind.split(':')[1]}")
            continue
        items = [v]
        if kind.startswith("list_"):
            base, rng = kind.split(":")
            lo, hi = map(int, rng.split("-"))
            items = [x.strip() for x in v.split("||")] if v else []
            if not lo <= len(items) <= hi:
                fails.append(f"template: {where} has {len(items)} items (allowed {lo}-{hi})")
            for it in items:
                if len(it) > LIM["list_item_chars"]:
                    warns.append(f"long text: {where} item {len(it)} chars")
                if base == "list_bubble" and not re.match(r"^(me|friend)\s*:", it):
                    fails.append(f"template: {where} bubble must start with 'me:' or 'friend:' -> '{it[:30]}'")
                if base == "list_bar":
                    m = re.match(r"^(.+)=\s*([\d.,]+)\s*$", it)
                    if not m:
                        fails.append(f"template: {where} bar must be 'label=number' -> '{it[:30]}'")
        else:
            lim = LIM["question_chars"] if p == "question" else LIM["text_ar_chars"] if kind == "text_ar" else \
                LIM["mixed_chars"] if kind == "mixed" else 10 ** 6
            if len(v) > lim:
                warns.append(f"long text: {where} {len(v)} chars (max {lim})")
        for it in items:
            text = re.sub(r"^(me|friend)\s*:", "", it)
            numbers_seen += [(where, x) for x in norm_nums(text.translate(ARABIC_DIGITS))]
            lat = latin_problems(text, brand_ok=brand)
            if lat and kind != "math" and not kind.startswith("list_math"):
                fails.append(f"french: {where} has Latin words {sorted(set(lat))}")
            elif lat:
                fails.append(f"french: {where} formula has words {sorted(set(lat))}")
            sp = spelling_problems(text)
            if sp:
                fails.append(f"spelling: {where} {sp}")
    return got


def validate(script, job, pack):
    fails, warns = [], []
    pack_nums, pack_ids, figs = pack_index(pack)
    assigned = job["styles"]
    if script.get("skin") != job["skin"]:
        fails.append(f"template: skin '{script.get('skin')}' but the job assigns '{job['skin']}'")
    lines = lines_of(script)
    used_styles, prev_tid, numbers_seen = [], None, []
    words = diac = 0
    no_diac = []
    for name, ln in lines:
        tid = ln["template"]
        if tid not in TEMPLATES:
            fails.append(f"template: {name} uses unknown template '{tid}'")
            continue
        style = tid.split(".")[0]
        if style != "universal":
            used_styles.append(style)
            if style not in assigned:
                fails.append(f"template: {name} uses style '{style}' not assigned ({', '.join(assigned)})")
        if name == "hook" and style != assigned[0]:
            fails.append(f"template: hook must use the opening style '{assigned[0]}', not '{style}'")
        if name == "end card":
            if tid != "universal.end_card":
                fails.append(f"template: end card must be universal.end_card, not {tid}")
        elif tid == "universal.end_card":
            fails.append(f"template: {name} uses universal.end_card before the end")
        if tid == prev_tid:
            warns.append(f"variety: {name} repeats template {tid}")
        prev_tid = tid
        got = check_params(name, ln, pack_nums, figs, fails, warns, numbers_seen)
        if name == "end card" and got.get("cta") and got["cta"] != expected_cta(job["kind"]):
            fails.append(f"template: end card cta '{got['cta']}' (this type needs '{expected_cta(job['kind'])}')")
        # voice
        bad = re.findall(r"[A-Za-z0-9٠-٩=+×÷/^()\[\]<>%∞√π]", ln["voice_ar"])
        if bad:
            fails.append(f"tashkeel: {name} voice_ar not Arabic-only: {''.join(sorted(set(bad)))}")
        for w in AR_WORD.findall(ln["voice_ar"]):
            if not strip_harakat(w):
                continue
            words += 1
            if HARAKAT.search(w):
                diac += 1
            else:
                no_diac.append(w)
        nw = len(AR_WORD.findall(ln["voice_ar"]))
        if nw > LIM["voice_words_per_line"] + 5:
            warns.append(f"long text: {name} voice {nw} words")
        if len(ln["caption_ar"].split()) > LIM["caption_ar_words"] + 2:
            warns.append(f"long text: {name} caption_ar {len(ln['caption_ar'].split())} words")
        sp = spelling_problems(ln["voice_ar"]) + spelling_problems(ln["caption_ar"])
        if sp:
            fails.append(f"spelling: {name} {sp}")
        lat = latin_problems(ln["caption_ar"], brand_ok=name == "end card")
        if lat:
            fails.append(f"french: {name} caption_ar has Latin words {sorted(set(lat))}")
        for fld in ("voice_en", "caption_en", "caption_ar"):
            numbers_seen += [(f"{name} {fld}", x) for x in norm_nums(ln[fld].translate(ARABIC_DIGITS))]
        for sid in ln["source_ids"]:
            if sid not in pack_ids:
                fails.append(f"ids: {name} source id not in pack: {sid}")
    for sid in script["source_ids"]:
        if sid not in pack_ids:
            fails.append(f"ids: script source id not in pack: {sid}")
    if len(set(used_styles)) < 2:
        fails.append(f"template: uses {len(set(used_styles))} style(s) {sorted(set(used_styles))}; needs 2-3")
    if no_diac:
        fails.append(f"tashkeel: {len(no_diac)} voice word(s) without harakat: {' '.join(no_diac[:8])}")
    # sympy
    checks = [{**c, "result": check_one(c)} for c in script["math_checks"]]
    for c in checks:
        if not c["result"]["ok"]:
            fails.append(f"sympy: {c['claim_en'][:80]} -> {c['result']['how'][:120]}")
    # numbers
    verified = set()
    for c in checks:
        if c["result"]["ok"] and c["expect"] == "equal":
            verified |= norm_nums(c["lhs"] + " " + c["rhs"] + " " + c["result"].get("lhs", "") + " " + c["result"].get("rhs", ""))
    allowed = set(pack_nums) | ({"3"} if job["kind"] == "key_idea" else set()) | ({"2"} if job["kind"] == "chapter" else set())
    for where, n in numbers_seen:
        if n in allowed:
            continue
        if n in verified:
            warns.append(f"numbers: {where} {n} is not in the pack but a passing sympy check verifies it")
        else:
            fails.append(f"numbers: {where} {n} is not in the source pack")
    est = round(words / WPS)
    lo, hi = job["target_s"]
    if not lo * 0.8 <= est <= hi * 1.2:
        warns.append(f"length: about {est} s of voice, target {lo}-{hi} s")
    return {"ok": not fails, "fails": list(dict.fromkeys(fails)), "warnings": list(dict.fromkeys(warns)),
            "tashkeel_pct": round(100 * diac / max(1, words), 1), "voice_words": words, "est_seconds": est,
            "declared_seconds": round(sum(ln["seconds"] for _, ln in lines)), "styles_used": sorted(set(used_styles)),
            "sympy": checks}


if __name__ == "__main__":  # python scripts/validate.py <script.json> <pack.json>
    s = json.load(open(sys.argv[1], encoding="utf-8"))
    p = json.load(open(sys.argv[2], encoding="utf-8"))
    r = validate(s.get("script", s), p["job"], p)
    print(json.dumps({k: v for k, v in r.items() if k != "sympy"}, ensure_ascii=False, indent=1))
