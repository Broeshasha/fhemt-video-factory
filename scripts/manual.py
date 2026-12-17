"""Write a script BY HAND (no API) for a job of the full plan, with the same checks as the batch.

  python scripts/manual.py show <job_id>          -> the job, its SOURCE PACK, and why an earlier try failed (if any)
  python scripts/manual.py save <script.json>     -> validate; if every check passes, save full/scripts/<job_id>.json
The script file is the bare script object (title, skin, styles, hook, scenes, end_card, source_ids, math_checks,
not_sourced) plus "job_id". Rules: scripts/script_prompt_v2.md, STYLE_MENU.md, PRONUNCIATION.md.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_full as G  # noqa: E402
from validate import validate  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")


def show(jid):
    pack = G.load_pack(jid)
    print(G.user_message(pack))
    att = G.FULL / "attempts" / f"{jid}.json"
    if att.exists():
        a = json.loads(att.read_text(encoding="utf-8"))
        print("\n\nEARLIER TRY FAILED THESE CHECKS (its script is in", att, "under 'script'):")
        for f in a.get("fails", []):
            print(" -", f)


def save(path):
    s = json.loads(Path(path).read_text(encoding="utf-8"))
    jid = s.pop("job_id")
    pack = G.load_pack(jid)
    v = validate(s, pack["job"], pack)
    if not v["ok"]:
        print("NOT SAVED - fix these and run save again:")
        for f in v["fails"]:
            print(" -", f)
        sys.exit(1)
    rec = {"id": jid, "job": pack["job"], "model": "claude-code (written in session, no API)", "attempt": 1,
           "script": s, "checks": v, "usage": {}, "cost_usd": 0.0, "batch_price": False}
    (G.FULL / "scripts" / f"{jid}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"SAVED {jid}: tashkeel {v['tashkeel_pct']} %, about {v['est_seconds']} s, "
          f"sympy {sum(c['result']['ok'] for c in v['sympy'])}/{len(v['sympy'])}, notes: {len(v['warnings'])}")
    for w in v["warnings"]:
        print("   note:", w)


if __name__ == "__main__":
    {"show": show, "save": save}[sys.argv[1]](sys.argv[2])
