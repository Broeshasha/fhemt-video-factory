"""FULL BATCH plan + source packs, built READ-ONLY from the checked content in C:\\kampuslink-content (v2\\ and tm\\).

  python scripts/plan_full.py        -> full/full_plan.json + full/packs/<job_id>.json (no key, nothing sent)

Order (founder brief): for every module: "chapter in 2 minutes" for each chapter, then "key idea" per skill (most
bac-frequent skills first), then "common mistake" (top misconceptions); then 30 marketing scripts.
One script per brain batch: a chapter shared by two streams (e.g. 3004 SE + 3014 Maths) gets ONE video, filed under
the first module of MODULE_ORDER, with the other module listed in `also_modules`.
Every fact in a pack carries a source id = path inside the content repo + '#' + the item, e.g.
  v2/brain/math_ch02.json#skill_cards/M-EXP-07      v2/brain/misconceptions/math.json#MC-MATH-001
  v2/out/3004/chapter_02/practice.json#p_08         v2/brain/math/bac_steps.json#3004/count/M-EXP-07
  v2/out/3001/chapter_01/svg/fig_1_1_nucleotide.svg (a figure of our art library)
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from menu import SKINS  # noqa: E402

CONTENT = Path(r"C:\kampuslink-content")
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "full"

# SE first (the pilot's priority), then the other SE subjects, then the Maths stream, then TM.
# English (3007) and French (3009) are left out: their lessons are in English / French, not in Arabic.
MODULE_ORDER = ["3004", "3002", "3001", "3003", "3005", "3006", "3008",
                "3014", "3012", "3011", "3013", "3015", "3016", "3017", "3018", "3019", "3020"]
SKIPPED_MODULES = {"3007": "English (lessons are in English)", "3009": "French (lessons are in French)"}
MODULE_NAME = {"3001": "SE SVT", "3002": "SE Physics", "3003": "SE Chemistry", "3004": "SE Maths",
               "3005": "History-Geography", "3006": "Philosophy", "3008": "Arabic literature",
               "3011": "Maths-stream SVT", "3012": "Maths-stream Physics", "3013": "Maths-stream Chemistry",
               "3014": "Maths-stream Maths", "3015": "TM Maths", "3016": "TM Civil engineering",
               "3017": "TM Electrical engineering", "3018": "TM Mechanical engineering",
               "3019": "TM Process engineering", "3020": "TM Philosophy"}
TARGET = {"chapter": [60, 120], "key_idea": [60, 90], "mistake": [30, 45],
          "mkt_quiz": [15, 45], "mkt_chat": [15, 45], "mkt_wrong_right": [15, 45], "mkt_bac_paper": [15, 45]}
MISTAKES_PER_CHAPTER = 3
L2 = ("ar", "en")


# ------------------------------------------------------------------ reading (never writes under CONTENT)
_cache = {}


def load(rel):
    if rel not in _cache:
        with open(CONTENT / rel, encoding="utf-8") as f:
            _cache[rel] = json.load(f)
    return _cache[rel]


def exists(rel):
    return (CONTENT / rel).exists()


def pick(d):
    return {k: d[k] for k in L2 if isinstance(d, dict) and k in d}


def pick_deep(x):
    if isinstance(x, dict):
        if x and set(x) <= {"ar", "fr", "en"}:
            return pick(x)
        return {k: pick_deep(v) for k, v in x.items()}
    if isinstance(x, list):
        return [pick_deep(v) for v in x]
    return x


class Batch:
    def __init__(self, root, name):
        self.root, self.name = root, name
        self.rel = f"{root}/brain/{name}.json"
        self.b = load(self.rel)
        self.subject = self.b["subject"]
        mods = self.b["modules"]
        self.modules = [m for m in MODULE_ORDER if m in mods]
        self.module = self.modules[0] if self.modules else None
        self.chapter = mods[self.module] if self.module else None
        self.key = f"{root}/{name}"

    def out(self, module=None):
        m = module or self.module
        return f"{self.root}/out/{m}/{self.b['modules'][m]}"


def all_batches():
    out = []
    for root in ("v2", "tm"):
        for f in sorted((CONTENT / root / "brain").glob("*.json")):
            d = load(f"{root}/brain/{f.name}")
            if "skill_cards" in d:
                out.append(Batch(root, f.stem))
    return out


def group(subject):
    return {"math": "math", "phy": "sci", "chem": "sci", "tech": "sci", "svt": "svt",
            "hg": "text", "philo": "text", "ar": "text"}.get(subject)


# ------------------------------------------------------------------ facts
def bac_counts(batch, module):
    rel = f"{batch.root}/brain/{batch.subject}/bac_steps.json"
    if not exists(rel) or module not in load(rel):
        return None
    steps = load(rel)[module]["bac_index"]
    c = Counter(s for v in steps.values() for s in v["skills"])
    years = sorted({v["year"] for v in steps.values()})
    yrs = {}
    for v in steps.values():
        for s in v["skills"]:
            yrs.setdefault(s, set()).add(v["year"])
    return rel, c, years, {k: sorted(v) for k, v in yrs.items()}, len(steps)


def bac_fact(batch, skill, module=None):
    m = module or batch.module
    bc = bac_counts(batch, m)
    if not bc:
        return None
    rel, c, years, yrs, total = bc
    y = yrs.get(skill, [])
    return {"source_id": f"{rel}#{m}/count/{skill}",
            "fact_en": (f"In our index of real bac papers for module {m} ({MODULE_NAME[m]}, {years[0]}-{years[-1]}, "
                        f"{total} scored questions in total), {c[skill]} scored questions use skill {skill}"
                        + (f", in {len(y)} different years ({y[0]}-{y[-1]})." if y else ".")),
            "count": c[skill], "total_scored_questions": total, "years_with_skill": len(y),
            "first_year": y[0] if y else None, "last_year": y[-1] if y else None}


def skill_card(batch, sid, full=True):
    sc = batch.b["skill_cards"][sid]
    out = {"source_id": f"{batch.rel}#skill_cards/{sid}", "skill_id": sid,
           "short_title": pick(sc["short_title"]), "key_idea": pick(sc["key_idea"])}
    if full:
        out["hint"] = pick(sc.get("hint", {}))
        out["worked_example"] = pick_deep(sc.get("worked_example", {}))
    return out


def mc_registry(batch):
    rel = f"{batch.root}/brain/misconceptions/{batch.subject}.json"
    return rel, {m["misconception_id"]: m for m in load(rel)["misconceptions"]}


def misconception(batch, mcid):
    rel, reg = mc_registry(batch)
    m = reg[mcid]
    return {"source_id": f"{rel}#{mcid}", "misconception_id": mcid, "skill_id": m["skill_id"],
            "mistake": pick(m["text"]), "fix": pick(m["fix"])}


def mistakes_of_skill(batch, skill):
    rel, reg = mc_registry(batch)
    return [misconception(batch, k) for k, m in reg.items() if m["skill_id"] == skill]


def mc_ranking(batch):
    """Misconceptions of this chapter ranked by how many quiz options (all streams) are built on them."""
    c = Counter()
    for opts in batch.b.get("option_misconceptions", {}).values():
        for q in opts.values():
            c.update(q.values())
    _, reg = mc_registry(batch)
    return [(k, n) for k, n in c.most_common() if k in reg and reg[k]["skill_id"] in batch.b["skill_cards"]]


def real_bac_item(batch, module, pid):
    out = f"{batch.root}/out/{module}/{batch.b['modules'][module]}"
    probs = {x["id"]: x for x in load(f"{out}/practice.json")["problems"]}
    p = probs[pid]
    if p.get("source", {}).get("type") != "bac":
        return None
    return {"source_id": f"{out}/practice.json#{pid}", "bac_id": p["source"].get("bac_id"),
            "source": p["source"], "source_line": pick(p.get("source_line", {})), "title": pick(p["title"]),
            "statement": pick(p["statement"]),
            "parts": [{"points": pt.get("points"), "solution_steps": [pick(s) for s in pt.get("solution_steps", [])],
                       "final_answer": pick(pt.get("final_answer", {}))} for pt in p.get("parts", [])]}


def real_bac_for_skill(batch, sid, limit=1):
    out = []
    for m in batch.modules:
        for key, skills in batch.b["links"].get(m, {}).get("practice", {}).items():
            if sid in skills:
                it = real_bac_item(batch, m, key.split("/")[0])
                if it and it["source_id"] not in [o["source_id"] for o in out]:
                    out.append(it)
            if len(out) >= limit:
                return out
    return out


def quiz_items_for_mc(batch, mcid, limit=2):
    out = []
    for m in batch.modules:
        om = batch.b.get("option_misconceptions", {}).get(m, {})
        rel = f"{batch.out(m)}/extras.json"
        if not exists(rel):
            continue
        qs = {q["id"]: q for q in load(rel)["questions"]}
        for qid, opts in om.items():
            wrong = [int(i) for i, k in opts.items() if k == mcid]
            if wrong and qid in qs:
                q = qs[qid]
                out.append({"source_id": f"{rel}#{qid}", "real_bac": q.get("source", {}).get("type") == "bac",
                            "prompt": pick(q["prompt"]), "options": pick(q["options"]),
                            "correct_index": q["correct_index"], "wrong_index_with_this_mistake": wrong,
                            "explanation": pick(q.get("explanation", {}))})
            if len(out) >= limit:
                return out
    return out


def chapter_title(batch):
    s = load(f"{batch.out()}/source.json")
    return {"source_id": f"{batch.out()}/source.json#chapter.title", **pick(s["chapter"]["title"])}


def figures(batch, limit=30):
    d = CONTENT / batch.out() / "svg"
    out = []
    if d.exists():
        for f in sorted(d.glob("*.svg")):
            if f.stem.endswith("_nolabels"):
                continue
            m = re.search(r"<title>([^<]*)</title>", f.read_text(encoding="utf-8", errors="ignore")[:600])
            out.append({"figure_id": f"{batch.out()}/svg/{f.name}", "title_en": m.group(1) if m else f.stem})
    return out[:limit]


# ------------------------------------------------------------------ packs
def pack_chapter(batch, job):
    skills = list(batch.b["skill_cards"])
    facts = [f for f in (bac_fact(batch, s) for s in skills) if f]
    return {"chapter_title": chapter_title(batch), "chapter_short_title": pick(batch.b["chapter_short_title"]),
            "skills_in_programme_order": [skill_card(batch, s, full=False) for s in skills],
            "bac_facts": facts, "one_worked_example": skill_card(batch, job["example_skill"]),
            "real_bac_item": real_bac_for_skill(batch, job["example_skill"]), "figures": figures(batch)}


def pack_key(batch, job):
    return {"chapter_title": chapter_title(batch), "skill": skill_card(batch, job["skill"]),
            "misconceptions_of_this_skill": mistakes_of_skill(batch, job["skill"])[:4],
            "bac_fact": bac_fact(batch, job["skill"]), "real_bac_item": real_bac_for_skill(batch, job["skill"]),
            "figures": figures(batch)}


def pack_mistake(batch, job):
    mc = misconception(batch, job["misconception"])
    return {"chapter_title": chapter_title(batch), "misconception": mc, "skill": skill_card(batch, mc["skill_id"]),
            "quiz_items_where_students_can_make_it": quiz_items_for_mc(batch, job["misconception"]),
            "bac_fact": bac_fact(batch, mc["skill_id"]), "figures": figures(batch)}


def pack_mkt_bac(batch, job):
    return {"chapter_title": chapter_title(batch),
            "real_bac_item": real_bac_item(batch, job["module"], job["practice_id"]),
            "skill": skill_card(batch, job["skill"], full=False), "bac_fact": bac_fact(batch, job["skill"])}


def pack_mkt_mc(batch, job):
    p = pack_mistake(batch, job)
    p.pop("figures")
    return p


BUILDERS = {"chapter": pack_chapter, "key_idea": pack_key, "mistake": pack_mistake, "mkt_bac_paper": pack_mkt_bac,
            "mkt_quiz": pack_mkt_mc, "mkt_chat": pack_mkt_mc, "mkt_wrong_right": pack_mkt_mc}


# ------------------------------------------------------------------ styles
LEAD = {"math": ["math_motion"], "sci": ["math_motion", "whiteboard"], "svt": ["whiteboard", "notebook"],
        "text": ["notebook", "kinetic"]}
POOL = {"math": ["notebook", "kinetic", "whiteboard"], "sci": ["notebook", "kinetic"], "svt": ["kinetic"],
        "text": ["whiteboard"]}
MKT_ROTATION = ["quiz", "chat", "wrong_right", "bac_paper"]


def style_set(job, n_job, has_bac_fact, has_real_bac):
    g = group(job["subject"])
    lead = LEAD[g][n_job % len(LEAD[g])]
    pool = [s for s in POOL[g] + LEAD[g] if s != lead]
    other = pool[n_job % len(pool)]
    k = job["kind"]
    if k == "chapter":
        return [lead, "big_numbers" if has_bac_fact else other, other if has_bac_fact else pool[(n_job + 1) % len(pool)]]
    if k == "key_idea":
        return [lead, "wrong_right", "bac_paper" if has_real_bac else other]
    if k == "mistake":
        return ["wrong_right", lead] + (["kinetic"] if lead != "kinetic" else [])
    opening = job["kind"].replace("mkt_", "")
    third = "big_numbers" if has_bac_fact else lead
    return [opening, "kinetic", third if third not in (opening, "kinetic") else "notebook"]


def order_styles(styles, prev_opening):
    """Opening style (first) must differ from the previous video's opening style."""
    styles = list(dict.fromkeys(styles))
    if styles[0] == prev_opening:
        styles = styles[1:] + styles[:1]
    return styles


# ------------------------------------------------------------------ plan
def build_plan():
    batches = [b for b in all_batches() if b.module]
    by_module = {m: [] for m in MODULE_ORDER}
    for b in batches:
        by_module[b.module].append(b)
    jobs = []

    for m in MODULE_ORDER:
        bs = sorted(by_module[m], key=lambda b: b.chapter)
        chapters, keys, mistakes = [], [], []
        for b in bs:
            skills = list(b.b["skill_cards"])
            counts = {s: (bac_fact(b, s) or {}).get("count", 0) for s in skills}
            example = max(skills, key=lambda s: (counts[s], bool(b.b["skill_cards"][s].get("worked_example"))))
            base = {"subject": b.subject, "batch": b.key, "module": m, "chapter": b.chapter,
                    "also_modules": b.modules[1:]}
            chapters.append({"id": f"CH-{m}-{b.chapter[-2:]}", "kind": "chapter", **base, "example_skill": example})
            for i, s in enumerate(skills):
                keys.append(({"id": f"KEY-{m}-{s}", "kind": "key_idea", **base, "skill": s, "bac_count": counts[s]},
                             (-counts[s], b.chapter, i)))
            for r, (mc, n) in enumerate(mc_ranking(b)[:MISTAKES_PER_CHAPTER]):
                mistakes.append(({"id": f"MIST-{m}-{mc}", "kind": "mistake", **base, "misconception": mc,
                                  "quiz_options_using_it": n}, (r, -n, b.chapter)))
        jobs += chapters + [k for k, _ in sorted(keys, key=lambda x: x[1])] + [k for k, _ in sorted(mistakes, key=lambda x: x[1])]

    jobs += marketing_jobs(batches)
    seen, out = set(), []
    for j in jobs:  # a skill / misconception shared by two chapters of one module: keep its first chapter only
        if j["id"] not in seen:
            seen.add(j["id"])
            out.append(j)
    return out


def marketing_jobs(batches):
    """30 honest promos: rotation Quiz -> Text-message -> Wrong vs Right -> Bac Paper, subjects rotating."""
    subj_cycle = ["math", "phy", "svt", "chem", "hg", "philo", "ar", "tech"]
    first = {}
    for b in batches:
        first.setdefault(b.subject, []).append(b)
    # misconceptions ranked per subject (quiz options built on them), with at least one quiz item for the Quiz style
    ranked = {}
    for s, bs in first.items():
        lst = []
        for b in bs:
            for mc, n in mc_ranking(b)[:6]:
                lst.append((n, b, mc))
        ranked[s] = sorted(lst, key=lambda x: -x[0])
    used = set()

    def next_mc(subject, need_quiz):
        for n, b, mc in ranked.get(subject, []):
            if (b.key, mc) in used:
                continue
            if need_quiz and not quiz_items_for_mc(b, mc, 1):
                continue
            used.add((b.key, mc))
            return b, mc
        return None

    # real bac items for the Bac Paper style: the pilot item first, then short maths / SVT items with an answer
    bac_items = [("v2/math_ch02", "3004", "p_08", "M-EXP-09")]
    for b in batches:
        if b.subject not in ("math", "svt"):
            continue
        for m in b.modules:
            out = b.out(m)
            if not exists(f"{out}/practice.json"):
                continue
            for key, skills in b.b["links"].get(m, {}).get("practice", {}).items():
                pid = key.split("/")[0]
                it = real_bac_item(b, m, pid)
                if not it or not it["parts"] or not it["parts"][0]["final_answer"]:
                    continue
                size = len(it["statement"].get("ar", "")) + sum(len(json.dumps(p, ensure_ascii=False)) for p in it["parts"])
                bac_items.append((b.key, m, pid, skills[0], size))
    seen_ch, bac_queue = set(), []
    for t in [bac_items[0]] + sorted(bac_items[1:], key=lambda x: x[4]):
        if (t[0], t[1]) in seen_ch or len(bac_queue) >= 7:
            continue
        seen_ch.add((t[0], t[1]))
        bac_queue.append(t)
    bmap = {b.key: b for b in batches}

    jobs, si = [], 0
    for i in range(30):
        style = MKT_ROTATION[i % 4]
        if style == "bac_paper":
            bk, m, pid, skill = bac_queue.pop(0)[:4]
            b = bmap[bk]
            jid = "MKT-BAC30-2021-S2-E2-Q3" if pid == "p_08" and m == "3004" and b.name == "math_ch02" else f"MKT-{i + 1:02d}-BAC-{m}-{pid}"
            jobs.append({"id": jid, "kind": "mkt_bac_paper", "subject": b.subject, "batch": bk, "module": m,
                         "chapter": b.b["modules"][m], "practice_id": pid, "skill": skill})
            continue
        for _ in range(len(subj_cycle)):
            s = subj_cycle[si % len(subj_cycle)]
            si += 1
            got = next_mc(s, style == "quiz")
            if got:
                break
        b, mc = got
        jobs.append({"id": f"MKT-{i + 1:02d}-{style.upper().replace('_', '')}-{mc}", "kind": f"mkt_{style}",
                     "subject": b.subject, "batch": b.key, "module": b.module, "chapter": b.chapter,
                     "misconception": mc})
    return jobs


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "packs").mkdir(exist_ok=True)
    batches = {b.key: b for b in all_batches()}
    jobs = build_plan()
    prev_open, n = None, Counter()
    for i, j in enumerate(jobs):
        b = batches[j["batch"]]
        if j["kind"].startswith("mkt_") and j["kind"] != "mkt_bac_paper":
            b = Batch(b.root, b.name)  # marketing misconception jobs use the batch's own first module
        pack = BUILDERS[j["kind"]](b, j)
        has_fact = any(f and f.get("count") for f in ([pack.get("bac_fact")] + pack.get("bac_facts", [])))
        has_real = bool(pack.get("real_bac_item"))
        n[(j["kind"], j["subject"])] += 1
        styles = order_styles(style_set(j, n[(j["kind"], j["subject"])], has_fact, has_real), prev_open)
        if not pack.get("figures"):
            pack.pop("figures", None)
        j["styles"], j["skin"], j["target_s"] = styles, SKINS[i % len(SKINS)], TARGET[j["kind"]]
        prev_open = styles[0]
        (OUT / "packs" / f"{j['id']}.json").write_text(
            json.dumps({"job": j, "sources": pack}, ensure_ascii=False, indent=1), encoding="utf-8")
    plan = {"note": "Full script batch plan. Built read-only from C:\\kampuslink-content (v2 + tm). Order = run order.",
            "skipped_modules": SKIPPED_MODULES, "jobs": jobs}
    (OUT / "full_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    c = Counter(j["kind"] for j in jobs)
    print(len(jobs), "jobs:", dict(c))
    print("per module:", dict(Counter(j["module"] for j in jobs)))


if __name__ == "__main__":
    main()
