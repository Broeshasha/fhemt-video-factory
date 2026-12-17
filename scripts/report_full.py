"""Write the full-batch scripts into the content repo (new folder video_scripts\\ only), the review sheets, the morning
report, and commit + push that folder. No API key needed.

  python scripts/report_full.py            -> rewrite every output from full/state.json + full/scripts/*.json
  python scripts/report_full.py --commit   -> same, then git commit + push C:\\kampuslink-content\\video_scripts
Only video_scripts\\ is ever written in the content repo; the checked content (v2\\, tm\\, ...) is never touched.
"""
import json
import os
import shutil
import subprocess
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plan_full import MODULE_NAME, SKIPPED_MODULES  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FULL = ROOT / "full"
CONTENT = Path(os.environ.get("FHEMT_CONTENT_REPO", r"C:\kampuslink-content"))
DEST = CONTENT / "video_scripts"
TYPE_LABEL = {"chapter": "Chapter in 2 minutes", "key_idea": "Key idea", "mistake": "Common mistake",
              "mkt_quiz": "Marketing · Quiz", "mkt_chat": "Marketing · Text-message", "mkt_wrong_right":
              "Marketing · Wrong vs Right", "mkt_bac_paper": "Marketing · Bac Paper"}
SUBJECT = {"math": "Maths", "phy": "Physics", "chem": "Chemistry", "svt": "SVT", "hg": "History-Geo",
           "philo": "Philosophy", "ar": "Arabic", "tech": "Technology"}


def esc(s):
    return (str(s) if s is not None else "").replace("|", "\\|").replace("\n", " ")


def folder(job):
    return "marketing" if job["kind"].startswith("mkt_") else job["module"]


def render(rec):
    job, s, v = rec["job"], rec["script"], rec["checks"]
    lo, hi = job["target_s"]
    out = [f"### {rec['id']} — {esc(s['title']['en'])}", "", f"**{esc(s['title']['ar'])}**", "",
           f"- {TYPE_LABEL[job['kind']]} · {SUBJECT.get(job['subject'], job['subject'])} · module {job['module']}"
           + (f" (+{', '.join(job['also_modules'])})" if job.get("also_modules") else "")
           + f" · skin `{s['skin']}` · styles {', '.join(f'`{x}`' for x in job['styles'])}",
           f"- Target {lo}-{hi} s · voice ≈ **{v['est_seconds']} s** · tashkeel {v['tashkeel_pct']} % · sympy "
           f"{sum(c['result']['ok'] for c in v['sympy'])}/{len(v['sympy'])} · cost ${rec['cost_usd']:.4f}"
           + (f" · attempt {rec['attempt']}" if rec.get("attempt", 1) > 1 else ""), "",
           "| # | s | template · params | voice ar | voice en | caption ar / en |", "|---|---|---|---|---|---|"]
    lines = [("hook", s["hook"])] + [(str(i), x) for i, x in enumerate(s["scenes"], 1)] + [("end", s["end_card"])]
    for name, ln in lines:
        ps = "<br>".join(f"{esc(p['name'])}: {esc(p['value'])}" for p in ln["params"])
        out.append(f"| {name} | {ln['seconds']:g} | `{ln['template']}`<br>{ps} | <div dir=\"rtl\">{esc(ln['voice_ar'])}</div> | "
                   f"{esc(ln['voice_en'])} | <div dir=\"rtl\">{esc(ln['caption_ar'])}</div>{esc(ln['caption_en'])} |")
    out += ["", "Sources: " + ", ".join(f"`{x}`" for x in s["source_ids"])]
    for c in v["sympy"]:
        out.append(f"- sympy {'PASS' if c['result']['ok'] else 'FAIL'}: {esc(c['claim_en'])} · `{esc(c['lhs'])}` "
                   f"{'=' if c['expect'] == 'equal' else '≠'} `{esc(c['rhs'])}`")
    if v["warnings"]:
        out.append("- Notes: " + "; ".join(esc(w) for w in v["warnings"]))
    if s.get("not_sourced"):
        out.append("- Left out (no source): " + "; ".join(esc(x) for x in s["not_sourced"]))
    return "\n".join(out) + "\n"


def load_records():
    recs = {}
    for f in sorted((FULL / "scripts").glob("*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        recs[r["id"]] = r
    return recs


def write_all(state, plan):
    DEST.mkdir(exist_ok=True)
    for f in ("STYLE_MENU.md", "PRONUNCIATION.md"):
        shutil.copyfile(ROOT / f, DEST / f)
    shutil.copyfile(ROOT / "scripts" / "style_menu.json", DEST / "style_menu.json")
    recs = load_records()
    order = {j["id"]: i for i, j in enumerate(plan)}
    groups = defaultdict(list)
    for jid, r in recs.items():
        d = DEST / folder(r["job"])
        d.mkdir(exist_ok=True)
        (d / f"{jid}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        groups[folder(r["job"])].append(r)
    for g, rs in groups.items():
        rs.sort(key=lambda r: order.get(r["id"], 10 ** 6))
        title = "Marketing (30 honest promos)" if g == "marketing" else f"Module {g} — {MODULE_NAME.get(g, '')}"
        c = Counter(TYPE_LABEL[r["job"]["kind"]] for r in rs)
        head = [f"# Video scripts — {title}", "",
                "Arabic voice lines carry full tashkeel for the voice; English beside every line is for review only. "
                "Every scene = one template of `../STYLE_MENU.md` + its params. Sources = ids in the checked content.", "",
                "Scripts here: " + ", ".join(f"{k}: {v}" for k, v in c.items()), "", "---", ""]
        (DEST / g / "REVIEW.md").write_text("\n".join(head) + "\n---\n\n".join(render(r) for r in rs), encoding="utf-8")
    fdir = DEST / "_failed"
    if fdir.exists():
        shutil.rmtree(fdir)
    failed = {j: s for j, s in state["jobs"].items() if s["status"] == "failed"}
    if failed:
        fdir.mkdir(exist_ok=True)
        lines = ["# Scripts that failed the checks twice (not used)", "",
                 "| job | type | why (last attempt) |", "|---|---|---|"]
        pj = {j["id"]: j for j in plan}
        for jid, s in failed.items():
            lines.append(f"| {jid} | {pj[jid]['kind']} | {esc('; '.join(s.get('fails', []))[:600])} |")
            src = FULL / "attempts" / f"{jid}.json"
            if src.exists():
                shutil.copyfile(src, fdir / f"{jid}.json")
        (fdir / "FAILED.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    write_readme(state, plan, recs)
    write_morning(state, plan, recs)


def write_readme(state, plan, recs):
    lines = ["# video_scripts — Fhemt video factory output", "",
             "Written by the video factory (C:\\fhemt-video-factory, scripts/batch_run.py). Nothing else in this repo "
             "was changed: the checked content (v2\\, tm\\) is the read-only source.", "",
             "- `<module>/REVIEW.md` — readable review sheet (Arabic voice | English) of every script of the module",
             "- `<module>/<job>.json` — one script: template scenes, voice lines, captions, source ids, checks, cost",
             "- `marketing/` — the 30 marketing scripts · `_failed/` — scripts that failed the checks twice",
             "- `STYLE_MENU.md` (+ `style_menu.json`) — the fixed scene templates · `PRONUNCIATION.md` — the one shared "
             "pronunciation file", "- `MORNING_REPORT.md` — counts, failures, spend", ""]
    (DEST / "README.md").write_text("\n".join(lines), encoding="utf-8")


def money(x):
    return f"${x:,.2f}"


def write_morning(state, plan, recs):
    pj = {j["id"]: j for j in plan}
    st = Counter(s["status"] for s in state["jobs"].values())
    done = [pj[j] for j in recs]
    by_type = Counter(TYPE_LABEL[j["kind"]] for j in done)
    by_subj = Counter(SUBJECT.get(j["subject"], j["subject"]) for j in done)
    table = defaultdict(Counter)
    for j in done:
        table[SUBJECT.get(j["subject"], j["subject"])][TYPE_LABEL[j["kind"]]] += 1
    types = [t for t in TYPE_LABEL.values() if by_type[t]]
    failed = [j for j, s in state["jobs"].items() if s["status"] == "failed"]
    not_run = [j for j, s in state["jobs"].items() if s["status"] in ("pending", "requeue")]
    spent = state.get("spent", 0.0)
    start = state.get("start_credit")
    cache_r = sum(r["usage"].get("cache_read_input_tokens", 0) or 0 for r in recs.values())
    cache_w = sum(r["usage"].get("cache_creation_input_tokens", 0) or 0 for r in recs.values())
    retried_ok = sum(1 for r in recs.values() if r.get("attempt", 1) > 1)
    manual = sum(1 for r in recs.values() if str(r.get("model", "")).startswith("claude-code"))
    warn_count = sum(len(r["checks"]["warnings"]) for r in recs.values())
    lines = [f"# MORNING REPORT — video script batch ({time.strftime('%Y-%m-%d %H:%M')})", "",
             f"**Done: {len(recs)} of {len(plan)} scripts passed every check.** "
             f"Failed twice: {len(failed)}. Not run: {len(not_run)}." + (f" Stopped because: {state['stopped']}." if state.get("stopped") else ""), "",
             f"**Money:** spent about **{money(spent)}** (computed from the token counts the API returned)."
             + (f" Credit at the start: {money(start)} → left now about **{money(start - spent)}**." if start is not None else "")
             + " The Console (Billing) shows the exact figure.", "",
             f"**Prompt cache:** {cache_r:,} tokens read from cache, {cache_w:,} written (the pilot had 0 read).", "",
             "## Scripts per type", "", *[f"- {t}: {n}" for t, n in by_type.items()], "",
             "## Scripts per subject and type", "", "| subject | " + " | ".join(types) + " | total |",
             "|---|" + "---|" * (len(types) + 1)]
    for s in sorted(table):
        lines.append(f"| {s} | " + " | ".join(str(table[s][t]) for t in types) + f" | {sum(table[s].values())} |")
    lines += ["", "## Checks", "",
              "Every saved script passed: menu templates only (right styles, all params), sympy on every formula, "
              "100 % tashkeel on the voice, Arabic-only voice, no number outside our content, source ids that exist, "
              "no French words on screen, «البكالوريا» spelled one way.",
              f"- Written in the Claude Code session (no API cost) when the credit ran out, same checks: {manual}",
              f"- Passed on the 2nd try (re-queued once with the checker's notes): {retried_ok}",
              f"- Small notes on saved scripts (long text, length off target, repeated template): {warn_count} "
              "(listed under each script in REVIEW.md)", ""]
    if failed:
        lines += ["## Failed twice (not saved as scripts)", "", "See `_failed/FAILED.md`. First reasons:", ""]
        for j in failed[:40]:
            lines.append(f"- {j}: " + esc("; ".join(state["jobs"][j].get("fails", [])))[:200])
        lines.append("")
    if not_run:
        lines += ["## Not run", "", f"{len(not_run)} jobs were not sent"
                  + (f" ({state['stopped']})" if state.get("stopped") else "") + ". First ones: "
                  + ", ".join(not_run[:15]), ""]
    lines += ["## Left out on purpose", "",
              *[f"- Module {m}: {why}. These need scripts in their own language — your call." for m, why in SKIPPED_MODULES.items()],
              "- A chapter shared by two streams (e.g. SE 3004 and Maths 3014) has ONE video, filed under the first module.",
              "- Physics / chemistry have no real bac items in our practice data, so their marketing uses traps, not bac papers.", "",
              "## Where to read", "",
              "`C:\\kampuslink-content\\video_scripts\\<module>\\REVIEW.md` (one per module) and `video_scripts\\marketing\\REVIEW.md`.", ""]
    (DEST / "MORNING_REPORT.md").write_text("\n".join(lines), encoding="utf-8")
    (FULL / "MORNING_REPORT.md").write_text("\n".join(lines), encoding="utf-8")


def git(*args):
    return subprocess.run(["git", "-C", str(CONTENT), *args], capture_output=True, text=True, encoding="utf-8")


def commit_push(message, push=True):
    """Commit ONLY video_scripts/ (pathspec), never other changes in the content repo; push to origin main."""
    git("add", "--", "video_scripts")
    done = "nothing new to commit"
    if git("diff", "--cached", "--quiet", "--", "video_scripts").returncode:
        r = git("commit", "-m", message + "\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>", "--", "video_scripts")
        if r.returncode:
            return "commit failed: " + (r.stderr or r.stdout)[-300:]
        done = "committed"
    ahead = git("rev-list", "--count", "origin/main..HEAD").stdout.strip()
    if not push or ahead in ("", "0"):
        return done
    p = git("push", "origin", "HEAD:main")
    return done + (", pushed" if p.returncode == 0 else ", push failed (will retry next wave): " + (p.stderr or p.stdout)[-200:])


if __name__ == "__main__":
    state = json.loads((FULL / "state.json").read_text(encoding="utf-8"))
    plan = json.load(open(FULL / "full_plan.json", encoding="utf-8"))["jobs"]
    write_all(state, plan)
    print("written to", DEST)
    if "--commit" in sys.argv:
        print(commit_push("Video scripts: review sheets and report"))
