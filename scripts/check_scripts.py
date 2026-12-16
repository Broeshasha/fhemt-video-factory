"""Check generated scripts and write the readable report (no API key needed).

  python scripts/check_scripts.py pilot

Reads pilot/raw/results.jsonl + pilot/packs/*.json. Writes:
  pilot/scripts/<id>.json    one JSON per script (script + checks + usage)
  pilot/PILOT_SCRIPTS.md     readable review sheet (ar | en side by side)
  pilot/COST.md              real cost from the batch usage + estimate for the full batch
Checks: sympy (every math_check), numbers on screen/voice must appear in the source pack, source ids must exist in
the pack, voice_ar must be Arabic only (no digits / Latin / symbols), tashkeel coverage, estimated length.
"""
import json
import random
import re
import sys
from pathlib import Path

import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

ROOT = Path(__file__).resolve().parent.parent
WPS = 2.3  # Arabic words per second (timing estimate)

# Sonnet 5.5 prices, $ per million tokens, Message Batches = 50% of standard on every token type.
PRICE = {"input": 2.00, "output": 10.00, "cache_read": 0.10, "cache_write_5m": 2.50, "cache_write_1h": 4.00}
BATCH = 0.5

# ------------------------------------------------------------------ sympy
X = sp.Symbol("x")
ALLOWED = {n: getattr(sp, n) for n in
           ["exp", "log", "sqrt", "diff", "limit", "Rational", "oo", "pi", "E", "sin", "cos", "Abs", "Integer",
            "Float", "Symbol", "Function", "ln"] if hasattr(sp, n)}
ALLOWED["ln"] = sp.log
ALLOWED["u"] = sp.Function("u")
ALLOWED["v"] = sp.Function("v")
BAD = re.compile(r"__|import|lambda|exec|eval|open|[A-Za-z_]\s*\.|['\"`;\[\]{}]")


def parse(s, positive):
    if BAD.search(s):
        raise ValueError(f"refused expression: {s!r}")
    s = s.replace("^", "**").replace("′", "'")
    names = set(re.findall(r"[A-Za-z_][A-Za-z_0-9]*", s)) - set(ALLOWED)
    local = dict(ALLOWED)
    for n in names:
        local[n] = sp.Symbol(n, positive=True) if positive else sp.Symbol(n, real=True)
    local["__builtins__"] = {}
    return parse_expr(s, local_dict={}, global_dict=local, transformations=standard_transformations, evaluate=True)


def concrete(e):
    """Replace undefined functions u(x), v(x) by concrete ones so identities can be spot-checked."""
    for f, rep in ((sp.Function("u"), lambda a: a ** 2 + 3 * a + 1), (sp.Function("v"), lambda a: 2 * a + 5)):
        e = e.replace(f, rep)
    return e.doit()


def spot(diff_expr, positive, n=6):
    syms = sorted(diff_expr.free_symbols, key=str)
    vals = []
    rnd = random.Random(7)
    for _ in range(n):
        sub = {s: sp.Rational(rnd.randint(11, 39), 10) for s in syms}  # positive values keep ln/sqrt defined
        v = complex(sp.N(diff_expr.subs(sub), 30))
        vals.append(abs(v))
    return vals


def check_one(c):
    try:
        lhs, rhs = parse(c["lhs"], c["assume_positive"]), parse(c["rhs"], c["assume_positive"])
        lhs, rhs = concrete(lhs.doit()), concrete(rhs.doit())
        d = sp.simplify(sp.expand_log(lhs - rhs, force=c["assume_positive"]))
        tol = float(c.get("tolerance") or 0)
        if d.free_symbols:
            vals = spot(d, c["assume_positive"])
            is_equal = max(vals) < 1e-9
            how = "numeric spot check at 6 points"
        else:
            val = abs(complex(sp.N(d, 30)))
            is_equal = val <= (tol if tol > 0 else 1e-12)
            how = f"exact (|diff| = {val:.3g})" if tol == 0 else f"tolerance {tol} (|diff| = {val:.3g})"
        ok = is_equal if c["expect"] == "equal" else not is_equal
        return {"ok": ok, "how": how, "lhs": str(lhs), "rhs": str(rhs)}
    except Exception as ex:  # report, never hide
        return {"ok": False, "how": f"ERROR: {type(ex).__name__}: {ex}"}


# ------------------------------------------------------------------ text checks
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉", "01234567890123456789")
NUM = re.compile(r"\d+(?:[.,]\d+)?")
HARAKAT = re.compile(r"[\u064B-\u0652\u0670]")
AR_WORD = re.compile(r"[\u0621-\u064A\u0671-\u06D3\u064B-\u0652\u0670\u0640]+")


def norm_nums(text):
    out = set()
    for n in NUM.findall(text.translate(SUP)):
        n = n.replace(",", ".")
        out.add(n.rstrip("0").rstrip(".") if "." in n else n.lstrip("0") or "0")
    return out


def lines_of(script):
    return [("hook", script["hook"])] + [(f"scene {i}", s) for i, s in enumerate(script["scenes"], 1)] + \
           [("end card", script["end_card"])]


def text_checks(script, pack):
    pack_txt = json.dumps(pack, ensure_ascii=False)
    pack_nums = norm_nums(pack_txt)
    pack_ids = set(re.findall(r'"source_id": "([^"]+)"', pack_txt))
    res = {"numbers_not_in_pack": [], "bad_source_ids": [], "voice_ar_non_arabic": [], "words": 0, "words_diacritised": 0}
    for name, ln in lines_of(script):
        for fld in ("voice_en", "caption_en", "on_screen"):
            for n in norm_nums(ln[fld]) - pack_nums:
                res["numbers_not_in_pack"].append(f"{name} {fld}: {n}")
        for sid in ln["source_ids"]:
            if sid not in pack_ids:
                res["bad_source_ids"].append(f"{name}: {sid}")
        bad = re.findall(r"[A-Za-z0-9\u0660-\u0669=+×÷/^()\[\]<>%∞√π]", ln["voice_ar"])
        if bad:
            res["voice_ar_non_arabic"].append(f"{name}: {''.join(sorted(set(bad)))}")
        for w in AR_WORD.findall(ln["voice_ar"]):
            res["words"] += 1
            res["words_diacritised"] += bool(HARAKAT.search(w))
    for sid in script["source_ids"]:
        if sid not in pack_ids:
            res["bad_source_ids"].append(f"script: {sid}")
    res["tashkeel_pct"] = round(100 * res["words_diacritised"] / max(1, res["words"]), 1)
    res["est_seconds"] = round(res["words"] / WPS)
    res["declared_seconds"] = round(sum(ln["seconds"] for _, ln in lines_of(script)))
    return res


# ------------------------------------------------------------------ cost
def cost_of(usage):
    cc = usage.get("cache_creation") or {}
    w1h = cc.get("ephemeral_1h_input_tokens", 0) or 0
    w5m = cc.get("ephemeral_5m_input_tokens", 0) or 0
    if not cc:
        w5m = usage.get("cache_creation_input_tokens", 0) or 0
    usd = BATCH * (usage.get("input_tokens", 0) * PRICE["input"] + usage.get("output_tokens", 0) * PRICE["output"]
                   + (usage.get("cache_read_input_tokens", 0) or 0) * PRICE["cache_read"]
                   + w5m * PRICE["cache_write_5m"] + w1h * PRICE["cache_write_1h"]) / 1e6
    return round(usd, 5)


# ------------------------------------------------------------------ report
def md_escape(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


def render(sid, job, script, tc, checks, usage, usd):
    lo, hi = job["target_s"]
    ids = {k: job[k] for k in ("module", "batch", "skill", "example_skill", "misconception", "practice_id") if k in job}
    sym_ok = all(c["result"]["ok"] for c in checks)
    out = [f"## {sid} — {script['title']['en']}", "", f"**{script['title']['ar']}**", "",
           f"- Type: **{job['kind']}** · subject {job['subject']} · ids: `{json.dumps(ids, ensure_ascii=False)}`",
           f"- Target length: {lo}-{hi} s · estimated from voice: **{tc['est_seconds']} s** "
           f"({tc['words']} Arabic words at {WPS} w/s) · scene timings add up to {tc['declared_seconds']} s",
           f"- Tashkeel on voice lines: {tc['tashkeel_pct']} % of words · voice lines Arabic-only: "
           f"{'yes' if not tc['voice_ar_non_arabic'] else 'NO: ' + '; '.join(tc['voice_ar_non_arabic'])}",
           f"- Cost of this script (batch): ${usd:.4f} · tokens in {usage.get('input_tokens')} + cache read "
           f"{usage.get('cache_read_input_tokens')} + cache write {usage.get('cache_creation_input_tokens')}, "
           f"out {usage.get('output_tokens')}", "",
           f"**HOOK (first 3 s)** — {md_escape(script['hook']['caption_en'])}", "",
           "| # | s | on screen (visual) | voice ar | voice en | caption ar / en |", "|---|---|---|---|---|---|"]
    for name, ln in lines_of(script):
        vis = md_escape(ln["visual"]) + (f"<br>**`{md_escape(ln['on_screen'])}`**" if ln["on_screen"] else "")
        out.append(f"| {name} | {ln['seconds']:g} | {vis} | <div dir=\"rtl\">{md_escape(ln['voice_ar'])}</div> | "
                   f"{md_escape(ln['voice_en'])} | <div dir=\"rtl\">{md_escape(ln['caption_ar'])}</div>"
                   f"{md_escape(ln['caption_en'])} |")
    out += ["", f"**End card:** {md_escape(script['end_card']['on_screen'])} — {md_escape(script['end_card']['voice_en'])}",
            "", "**Sources:** " + ", ".join(f"`{s}`" for s in script["source_ids"]), ""]
    if checks:
        out.append(f"**Sympy check: {'ALL PASS' if sym_ok else 'FAILURES'}** ({sum(c['result']['ok'] for c in checks)}/{len(checks)})")
        for c in checks:
            out.append(f"- {'PASS' if c['result']['ok'] else '**FAIL**'} · {md_escape(c['claim_en'])} · "
                       f"`{md_escape(c['lhs'])}` {'=' if c['expect'] == 'equal' else '≠'} `{md_escape(c['rhs'])}` · {c['result']['how']}")
    else:
        out.append("**Sympy check:** no maths in this script (nothing to check).")
    if tc["numbers_not_in_pack"]:
        out.append("\n**Numbers not found in the source pack (review):** " + "; ".join(tc["numbers_not_in_pack"]))
    if tc["bad_source_ids"]:
        out.append("\n**Source ids not in the pack (review):** " + "; ".join(tc["bad_source_ids"]))
    if script["not_sourced"]:
        out.append("\n**Writer could not source (left out):** " + "; ".join(md_escape(x) for x in script["not_sourced"]))
    return "\n".join(out) + "\n"


def main(run):
    run_dir = ROOT / run
    plan = {j["id"]: j for j in json.load(open(run_dir / f"{run}_plan.json", encoding="utf-8"))["jobs"]}
    (run_dir / "scripts").mkdir(exist_ok=True)
    results = [json.loads(l) for l in open(run_dir / "raw" / "results.jsonl", encoding="utf-8")]
    results.sort(key=lambda r: list(plan).index(r["custom_id"]))
    sections, summary, costs, failures = [], [], {}, []
    for r in results:
        sid, job = r["custom_id"], plan[r["custom_id"]]
        if r["result"]["type"] != "succeeded":
            failures.append(f"{sid}: {r['result']['type']} {json.dumps(r['result'].get('error'))[:300]}")
            continue
        msg = r["result"]["message"]
        usage = msg["usage"]
        usd = cost_of(usage)
        costs.setdefault(job["kind"], []).append(usd)
        if msg["stop_reason"] != "end_turn":
            failures.append(f"{sid}: stop_reason {msg['stop_reason']}")
            continue
        text = next(b["text"] for b in msg["content"] if b["type"] == "text")
        script = json.loads(text)
        pack = json.load(open(run_dir / "packs" / f"{sid}.json", encoding="utf-8"))
        tc = text_checks(script, pack)
        checks = [{**c, "result": check_one(c)} for c in script["math_checks"]]
        (run_dir / "scripts" / f"{sid}.json").write_text(json.dumps(
            {"id": sid, "job": job, "model": msg["model"], "script": script, "checks": {"sympy": checks, **tc},
             "usage": usage, "cost_usd": usd}, ensure_ascii=False, indent=1), encoding="utf-8")
        sections.append(render(sid, job, script, tc, checks, usage, usd))
        summary.append(f"| {sid} | {job['kind']} | {job['target_s'][0]}-{job['target_s'][1]} | {tc['est_seconds']} | "
                       f"{tc['tashkeel_pct']} % | {sum(c['result']['ok'] for c in checks)}/{len(checks)} | "
                       f"{len(tc['numbers_not_in_pack'])} | {len(tc['bad_source_ids'])} | "
                       f"{'ok' if not tc['voice_ar_non_arabic'] else 'NO'} | ${usd:.4f} |")
    head = ["# PILOT SCRIPTS (10) — for review", "",
            "Arabic voice lines carry tashkeel for the SILMA voice; English beside every line is for review only.",
            "Sources: read-only checked content in `C:\\kampuslink-content\\v2` (ids in each section). "
            "Art: subject colour background, white flat shapes, one amber #FFB703 accent.", "",
            "| script | type | target s | est. s | tashkeel | sympy | numbers not in pack | bad ids | voice Arabic-only | cost |",
            "|---|---|---|---|---|---|---|---|---|---|", *summary, ""]
    if failures:
        head += ["**Failed requests:** " + "; ".join(failures), ""]
    (run_dir / "PILOT_SCRIPTS.md").write_text("\n".join(head) + "\n" + "\n---\n\n".join(sections), encoding="utf-8")
    total = sum(sum(v) for v in costs.values())
    cost = {"total_usd": round(total, 4), "per_type_avg_usd": {k: round(sum(v) / len(v), 5) for k, v in costs.items()},
            "failures": failures}
    (run_dir / "raw" / "cost.json").write_text(json.dumps(cost, indent=1), encoding="utf-8")
    print(json.dumps(cost, indent=1))
    print("\n".join(summary))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "pilot")
