"""Build SOURCE PACKS for video scripts from the checked content (READ-ONLY).

Content root: C:\\kampuslink-content\\v2 (brain\\, out\\) and C:\\kampuslink-content\\tm\\out.
Nothing under the content root is ever written. Packs go to pilot/packs/<job_id>.json.

Every fact in a pack carries a source id, e.g.
  brain/math_ch02.json#skill_cards/M-EXP-07
  MC-MATH-001                                   (brain/misconceptions/math.json)
  out/3004/chapter_02/practice.json#p_08        (real bac item, bac id in the pack)
  brain/math/bac_steps.json#3004/count/M-EXP-07 (number of scored SE bac questions using the skill)
"""
import json
import sys
from collections import Counter
from pathlib import Path

V2 = Path(r"C:\kampuslink-content\v2")
ROOT = Path(__file__).resolve().parent.parent
L2 = ("ar", "en")  # scripts are written in Arabic; English for the founder's review


def load(rel):
    with open(V2 / rel, encoding="utf-8") as f:
        return json.load(f)


def pick(d, langs=L2):
    return {k: d[k] for k in langs if isinstance(d, dict) and k in d}


def pick_deep(x):
    """Keep only ar/en in nested {ar,fr,en} dicts."""
    if isinstance(x, dict):
        if set(x) <= {"ar", "fr", "en"} and x:
            return pick(x)
        return {k: pick_deep(v) for k, v in x.items()}
    if isinstance(x, list):
        return [pick_deep(v) for v in x]
    return x


# ------------------------------------------------------------------ helpers
def subject_of_batch(batch):
    return batch.split("_")[0]


def freq_subject(subject):
    return {"math": "math", "phy": "phy", "chem": "phy", "svt": "svt"}[subject]


def bac_counts(subject, module):
    """Scored real-bac questions per skill for ONE module (e.g. 3004 = SE maths)."""
    steps = load(f"brain/{freq_subject(subject)}/bac_steps.json")[module]["bac_index"]
    c = Counter(s for v in steps.values() for s in v["skills"])
    years = sorted({v["year"] for v in steps.values()})
    yrs = {}
    for v in steps.values():
        for s in v["skills"]:
            yrs.setdefault(s, set()).add(v["year"])
    return c, years, {k: sorted(v) for k, v in yrs.items()}, len(steps)


def bac_fact(subject, module, skill):
    c, years, yrs, total = bac_counts(subject, module)
    y = yrs.get(skill, [])
    return {
        "source_id": f"brain/{freq_subject(subject)}/bac_steps.json#{module}/count/{skill}",
        "fact_en": (f"In our index of real bac papers for module {module} ({years[0]}-{years[-1]}, "
                    f"{total} scored questions in total), {c[skill]} scored questions use skill {skill}"
                    + (f", in {len(y)} different years ({y[0]}-{y[-1]})." if y else ".")),
        "count": c[skill], "total_scored_questions": total, "years_with_skill": len(y),
        "first_year": y[0] if y else None, "last_year": y[-1] if y else None,
    }


def skill_card(brain, batch, sid, full=True):
    sc = brain["skill_cards"][sid]
    out = {"source_id": f"brain/{batch}.json#skill_cards/{sid}", "skill_id": sid,
           "short_title": pick(sc["short_title"]), "key_idea": pick(sc["key_idea"])}
    if full:
        out["hint"] = pick(sc["hint"])
        out["worked_example"] = pick_deep(sc["worked_example"])
    return out


def misconceptions(subject, ids=None, skill=None):
    reg = load(f"brain/misconceptions/{subject}.json")["misconceptions"]
    out = []
    for m in reg:
        if (ids and m["misconception_id"] in ids) or (skill and m["skill_id"] == skill):
            out.append({"source_id": m["misconception_id"], "skill_id": m["skill_id"],
                        "mistake": pick(m["text"]), "fix": pick(m["fix"])})
    return out


def real_bac_item(module, chapter, pid):
    p = {x["id"]: x for x in load(f"out/{module}/{chapter}/practice.json")["problems"]}[pid]
    assert p.get("source", {}).get("type") == "bac", f"{pid} is not a real bac item"
    return {"source_id": f"out/{module}/{chapter}/practice.json#{pid}",
            "bac_id": p.get("source_refs", {}).get("bac_id"),
            "source": p["source"], "title": pick(p["title"]), "statement": pick(p["statement"]),
            "parts": [{"points": pt.get("points"), "solution_steps": [pick(s) for s in pt["solution_steps"]],
                       "final_answer": pick(pt.get("final_answer", {}))} for pt in p["parts"]]}


def real_bac_for_skill(brain, module, chapter, sid, limit=1):
    prac = brain["links"][module].get("practice", {})
    out = []
    for key, skills in prac.items():
        pid = key.split("/")[0]
        if sid in skills:
            try:
                out.append(real_bac_item(module, chapter, pid))
            except AssertionError:
                continue  # Fhemt bac-style item, not a real bac question
        if len(out) >= limit:
            break
    return out


def quiz_items_for_mc(brain, module, chapter, mc_id, limit=2):
    om = brain["option_misconceptions"][module]
    qs = {q["id"]: q for q in load(f"out/{module}/{chapter}/extras.json")["questions"]}
    out = []
    for qid, opts in om.items():
        wrong = [int(i) for i, m in opts.items() if m == mc_id]
        if wrong and qid in qs:
            q = qs[qid]
            out.append({"source_id": f"out/{module}/{chapter}/extras.json#{qid}",
                        "real_bac": q.get("source", {}).get("type") == "bac",
                        "prompt": pick(q["prompt"]), "options": pick(q["options"]),
                        "correct_index": q["correct_index"], "wrong_index_with_this_mistake": wrong,
                        "explanation": pick(q.get("explanation", {}))})
        if len(out) >= limit:
            break
    return out


def chapter_title(module, chapter):
    s = load(f"out/{module}/{chapter}/source.json")
    return {"source_id": f"out/{module}/{chapter}/source.json#chapter.title", **pick(s["chapter"]["title"])}


# ------------------------------------------------------------------ pack builders
def pack_chapter(job):
    b = load(f"brain/{job['batch']}.json")
    subj = subject_of_batch(job["batch"])
    m, ch = job["module"], b["modules"][job["module"]]
    return {"chapter_title": chapter_title(m, ch),
            "chapter_short_title": pick(b["chapter_short_title"]),
            "skills_in_programme_order": [skill_card(b, job["batch"], s, full=False) for s in b["skill_cards"]],
            "bac_facts": [bac_fact(subj, job.get("bac_module", m), s) for s in b["skill_cards"]],
            "one_worked_example": skill_card(b, job["batch"], job["example_skill"]),
            "real_bac_item": real_bac_for_skill(b, m, ch, job["example_skill"])}


def pack_key(job):
    b = load(f"brain/{job['batch']}.json")
    subj = subject_of_batch(job["batch"])
    m, ch = job["module"], b["modules"][job["module"]]
    return {"chapter_title": chapter_title(m, ch),
            "skill": skill_card(b, job["batch"], job["skill"]),
            "misconceptions_of_this_skill": misconceptions(subj, skill=job["skill"]),
            "bac_fact": bac_fact(subj, job.get("bac_module", m), job["skill"]),
            "real_bac_item": real_bac_for_skill(b, m, ch, job["skill"])}


def pack_mistake(job):
    b = load(f"brain/{job['batch']}.json")
    subj = subject_of_batch(job["batch"])
    m, ch = job["module"], b["modules"][job["module"]]
    mc = misconceptions(subj, ids=[job["misconception"]])[0]
    return {"chapter_title": chapter_title(m, ch), "misconception": mc,
            "skill": skill_card(b, job["batch"], mc["skill_id"]),
            "quiz_items_where_students_can_make_it": quiz_items_for_mc(b, m, ch, job["misconception"]),
            "bac_fact": bac_fact(subj, job.get("bac_module", m), mc["skill_id"])}


def pack_mkt_bac(job):
    b = load(f"brain/{job['batch']}.json")
    m, ch = job["module"], b["modules"][job["module"]]
    return {"chapter_title": chapter_title(m, ch), "real_bac_item": real_bac_item(m, ch, job["practice_id"]),
            "skill": skill_card(b, job["batch"], job["skill"], full=False)}


def pack_mkt_mistake(job):
    b = load(f"brain/{job['batch']}.json")
    subj = subject_of_batch(job["batch"])
    m, ch = job["module"], b["modules"][job["module"]]
    mc = misconceptions(subj, ids=[job["misconception"]])[0]
    return {"chapter_title": chapter_title(m, ch), "misconception": mc,
            "skill": skill_card(b, job["batch"], mc["skill_id"]),
            "bac_fact": bac_fact(subj, job.get("bac_module", m), mc["skill_id"])}


BUILDERS = {"chapter": pack_chapter, "key_idea": pack_key, "mistake": pack_mistake,
            "marketing_bac": pack_mkt_bac, "marketing_mistake": pack_mkt_mistake}


def build_all(plan_path):
    plan = json.load(open(plan_path, encoding="utf-8"))
    out_dir = Path(plan_path).parent / "packs"
    out_dir.mkdir(exist_ok=True)
    for job in plan["jobs"]:
        pack = {"job": job, "sources": BUILDERS[job["kind"]](job)}
        (out_dir / f"{job['id']}.json").write_text(json.dumps(pack, ensure_ascii=False, indent=1), encoding="utf-8")
        print(job["id"], "pack chars:", len(json.dumps(pack, ensure_ascii=False)))


if __name__ == "__main__":
    build_all(sys.argv[1] if len(sys.argv) > 1 else ROOT / "pilot" / "pilot_plan.json")
