"""Generate video scripts with the Anthropic Message Batches API (prompt caching on the shared system prompt).

  python scripts/gen_scripts.py build  [pilot]   -> pilot/requests.json  (no key needed, nothing sent)
  python scripts/gen_scripts.py submit [pilot]   -> sends the batch, waits, saves pilot/raw/results.jsonl

The API key is read ONLY from the ANTHROPIC_API_KEY environment variable of this process (set by run_pilot.ps1 from a
hidden Read-Host prompt). It is never printed, logged or written to disk.
"""
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = "claude-sonnet-5-5"   # cost-effective, strong Arabic; see pilot/COST.md for the choice
EFFORT = "high"
MAX_TOKENS = 32000  # the maths chapter used all of 20000 (thinking + JSON)

L2 = {"type": "object", "additionalProperties": False,
      "properties": {"ar": {"type": "string"}, "en": {"type": "string"}}, "required": ["ar", "en"]}
LINE = {"type": "object", "additionalProperties": False,
        "properties": {"seconds": {"type": "number"}, "visual": {"type": "string"}, "on_screen": {"type": "string"},
                       "voice_ar": {"type": "string"}, "voice_en": {"type": "string"},
                       "caption_ar": {"type": "string"}, "caption_en": {"type": "string"},
                       "source_ids": {"type": "array", "items": {"type": "string"}}},
        "required": ["seconds", "visual", "on_screen", "voice_ar", "voice_en", "caption_ar", "caption_en", "source_ids"]}
CHECK = {"type": "object", "additionalProperties": False,
         "properties": {"claim_en": {"type": "string"}, "lhs": {"type": "string"}, "rhs": {"type": "string"},
                        "assume_positive": {"type": "boolean"},
                        "expect": {"type": "string", "enum": ["equal", "not_equal"]},
                        "tolerance": {"type": "number"}},
         "required": ["claim_en", "lhs", "rhs", "assume_positive", "expect", "tolerance"]}
SCHEMA = {"type": "object", "additionalProperties": False,
          "properties": {"title": L2, "hook": LINE, "scenes": {"type": "array", "items": LINE}, "end_card": LINE,
                         "source_ids": {"type": "array", "items": {"type": "string"}},
                         "math_checks": {"type": "array", "items": CHECK},
                         "not_sourced": {"type": "array", "items": {"type": "string"}}},
          "required": ["title", "hook", "scenes", "end_card", "source_ids", "math_checks", "not_sourced"]}

TYPE_NAMES = {"chapter": "Chapter in 2 minutes", "key_idea": "Key idea", "mistake": "Common mistake",
              "marketing_bac": "Marketing: a real bac question in 30 seconds",
              "marketing_mistake": "Marketing: the trap to avoid"}


def system_prompt():
    tpl = (ROOT / "scripts" / "script_prompt.md").read_text(encoding="utf-8")
    pron = (ROOT / "PRONUNCIATION.md").read_text(encoding="utf-8")
    return tpl.replace("{{PRONUNCIATION}}", pron)


def user_message(pack):
    job = pack["job"]
    lo, hi = job["target_s"]
    return (f"JOB {job['id']}\nType: {TYPE_NAMES[job['kind']]} ({job['kind']}).\nSubject: {job['subject']}. "
            f"Target length: {lo}-{hi} seconds in total (hook + scenes + end card), "
            f"so about {int(lo * 2.3)}-{int(hi * 2.3)} Arabic words of voice.\n"
            "Write the script as JSON following the schema. Use only the SOURCE PACK below.\n\n"
            "SOURCE PACK:\n" + json.dumps(pack["sources"], ensure_ascii=False, indent=1))


def build(run, only=None):
    run_dir = ROOT / run
    plan = json.load(open(run_dir / f"{run}_plan.json", encoding="utf-8"))
    system = [{"type": "text", "text": system_prompt(), "cache_control": {"type": "ephemeral", "ttl": "1h"}}]
    reqs = []
    for job in plan["jobs"]:
        if only and job["id"] not in only:
            continue
        pack = json.load(open(run_dir / "packs" / f"{job['id']}.json", encoding="utf-8"))
        reqs.append({"custom_id": job["id"], "params": {
            "model": MODEL, "max_tokens": MAX_TOKENS, "system": system,
            "thinking": {"type": "adaptive"},
            "output_config": {"effort": EFFORT, "format": {"type": "json_schema", "schema": SCHEMA}},
            "messages": [{"role": "user", "content": user_message(pack)}]}})
    (run_dir / "requests.json").write_text(json.dumps(reqs, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(reqs)} requests -> {run}/requests.json (system prompt {len(system[0]['text'])} chars)")
    return reqs


def submit(run, only=None):
    import anthropic
    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("No key in this process. Run run_pilot.ps1 (it asks for the key at a hidden prompt).")
    reqs = build(run, only)
    client = anthropic.Anthropic()
    raw = ROOT / run / "raw"
    raw.mkdir(exist_ok=True)
    batch = client.messages.batches.create(requests=reqs)
    (raw / "batch_id.txt").write_text(batch.id, encoding="utf-8")
    print("Batch sent:", batch.id, "- waiting (usually a few minutes, max 24 h). Keep this window open.")
    while True:
        b = client.messages.batches.retrieve(batch.id)
        if b.processing_status == "ended":
            break
        print(time.strftime("%H:%M:%S"), b.processing_status, "processing:", b.request_counts.processing)
        time.sleep(30)
    print("Done. succeeded:", b.request_counts.succeeded, "errored:", b.request_counts.errored,
          "expired:", b.request_counts.expired)
    old = {}
    if only and (raw / "results.jsonl").exists():  # re-run of some jobs: keep the other results
        for line in open(raw / "results.jsonl", encoding="utf-8"):
            r = json.loads(line)
            old[r["custom_id"]] = r
        (raw / f"results_before_{batch.id}.jsonl").write_text(
            "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in old.values()), encoding="utf-8")
    for r in client.messages.batches.results(batch.id):
        old[r.custom_id] = r.model_dump(mode="json")
    with open(raw / "results.jsonl", "w", encoding="utf-8") as f:
        for r in old.values():
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"Results saved to {run}/raw/results.jsonl. Next: python scripts/check_scripts.py {run}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "build"
    run = sys.argv[2] if len(sys.argv) > 2 else "pilot"
    only = sys.argv[3].split(",") if len(sys.argv) > 3 else None   # e.g. CH-MATH-3004-02
    {"build": build, "submit": submit}[cmd](run, only)
