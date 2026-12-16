"""Requests for the FULL script batch: system prompt (cached 1 h), JSON schema, user message per job, prices.

  python scripts/gen_full.py      -> builds every request offline and prints sizes (no key, nothing sent)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from menu import SKINS, STYLES, TEMPLATES, prompt_text  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FULL = ROOT / "full"
MODEL = "claude-sonnet-5-5"   # chosen in the pilot: cost-effective, strong Arabic
EFFORT = "high"
MAX_TOKENS = {"chapter": 64000}  # pilot: the maths chapter ran out at 20000 (thinking + JSON)
MAX_TOKENS_DEFAULT = 32000

# Sonnet 5.5, $ per million tokens. Message Batches = 50 % of these on every token type.
PRICE = {"input": 2.00, "output": 10.00, "cache_read": 0.10, "cache_write_5m": 2.50, "cache_write_1h": 4.00}

L2 = {"type": "object", "additionalProperties": False,
      "properties": {"ar": {"type": "string"}, "en": {"type": "string"}}, "required": ["ar", "en"]}
PARAM = {"type": "object", "additionalProperties": False,
         "properties": {"name": {"type": "string"}, "value": {"type": "string"}}, "required": ["name", "value"]}
LINE = {"type": "object", "additionalProperties": False,
        "properties": {"seconds": {"type": "number"},
                       "template": {"type": "string", "enum": sorted(TEMPLATES)},
                       "params": {"type": "array", "items": PARAM},
                       "voice_ar": {"type": "string"}, "voice_en": {"type": "string"},
                       "caption_ar": {"type": "string"}, "caption_en": {"type": "string"},
                       "source_ids": {"type": "array", "items": {"type": "string"}}},
        "required": ["seconds", "template", "params", "voice_ar", "voice_en", "caption_ar", "caption_en", "source_ids"]}
CHECK = {"type": "object", "additionalProperties": False,
         "properties": {"claim_en": {"type": "string"}, "lhs": {"type": "string"}, "rhs": {"type": "string"},
                        "assume_positive": {"type": "boolean"},
                        "expect": {"type": "string", "enum": ["equal", "not_equal"]},
                        "tolerance": {"type": "number"}},
         "required": ["claim_en", "lhs", "rhs", "assume_positive", "expect", "tolerance"]}
SCHEMA = {"type": "object", "additionalProperties": False,
          "properties": {"title": L2, "skin": {"type": "string", "enum": SKINS},
                         "styles": {"type": "array", "items": {"type": "string", "enum": [s for s in STYLES if s != "universal"]}},
                         "hook": LINE, "scenes": {"type": "array", "items": LINE}, "end_card": LINE,
                         "source_ids": {"type": "array", "items": {"type": "string"}},
                         "math_checks": {"type": "array", "items": CHECK},
                         "not_sourced": {"type": "array", "items": {"type": "string"}}},
          "required": ["title", "skin", "styles", "hook", "scenes", "end_card", "source_ids", "math_checks", "not_sourced"]}

TYPE_NAMES = {"chapter": "Chapter in 2 minutes", "key_idea": "Key idea", "mistake": "Common mistake",
              "mkt_quiz": "Marketing — Quiz Countdown", "mkt_chat": "Marketing — Text-message / POV",
              "mkt_wrong_right": "Marketing — Wrong vs Right", "mkt_bac_paper": "Marketing — Bac Paper"}


def system_prompt():
    tpl = (ROOT / "scripts" / "script_prompt_v2.md").read_text(encoding="utf-8")
    pron = (ROOT / "PRONUNCIATION.md").read_text(encoding="utf-8")
    return tpl.replace("{{MENU}}", prompt_text()).replace("{{PRONUNCIATION}}", pron)


SYSTEM = [{"type": "text", "text": system_prompt(), "cache_control": {"type": "ephemeral", "ttl": "1h"}}]


def user_message(pack, feedback=None):
    job = pack["job"]
    lo, hi = job["target_s"]
    styles = job["styles"]
    msg = (f"JOB {job['id']}\nType: {TYPE_NAMES[job['kind']]} ({job['kind']}).\nSubject: {job['subject']} · module "
           f"{job['module']}" + (f" (same chapter also in module {', '.join(job['also_modules'])})" if job.get("also_modules") else "")
           + f".\nSkin: {job['skin']}.\nStyles: {', '.join(styles)} (opening style for the hook: {styles[0]}); "
           f"plus universal.*.\nTarget length: {lo}-{hi} seconds in total (hook + scenes + end card), so about "
           f"{int(lo * 2.3)}-{int(hi * 2.3)} Arabic words of voice.\n"
           "Write the script as JSON following the schema. Use only the SOURCE PACK below.\n\n"
           "SOURCE PACK:\n" + json.dumps(pack["sources"], ensure_ascii=False, indent=1))
    if feedback:
        msg += ("\n\nIMPORTANT — your previous script for this job was rejected by the automatic checker for these "
                "reasons. Write the whole script again and fix every one of them:\n- " + "\n- ".join(feedback[:25]))
    return msg


def params_for(pack, feedback=None):
    kind = pack["job"]["kind"]
    return {"model": MODEL, "max_tokens": MAX_TOKENS.get(kind, MAX_TOKENS_DEFAULT), "system": SYSTEM,
            "thinking": {"type": "adaptive"},
            "output_config": {"effort": EFFORT, "format": {"type": "json_schema", "schema": SCHEMA}},
            "messages": [{"role": "user", "content": user_message(pack, feedback)}]}


def cost_of(usage, batch=True):
    cc = usage.get("cache_creation") or {}
    w1h = cc.get("ephemeral_1h_input_tokens", 0) or 0
    w5m = cc.get("ephemeral_5m_input_tokens", 0) or 0
    if not cc:
        w5m = usage.get("cache_creation_input_tokens", 0) or 0
    usd = ((usage.get("input_tokens", 0) or 0) * PRICE["input"] + (usage.get("output_tokens", 0) or 0) * PRICE["output"]
           + (usage.get("cache_read_input_tokens", 0) or 0) * PRICE["cache_read"]
           + w5m * PRICE["cache_write_5m"] + w1h * PRICE["cache_write_1h"]) / 1e6
    return round(usd * (0.5 if batch else 1.0), 6)


def load_plan():
    return json.load(open(FULL / "full_plan.json", encoding="utf-8"))["jobs"]


def load_pack(jid):
    return json.load(open(FULL / "packs" / f"{jid}.json", encoding="utf-8"))


if __name__ == "__main__":
    jobs = load_plan()
    sizes = [len(user_message(load_pack(j["id"]))) for j in jobs]
    print(f"{len(jobs)} requests; system prompt {len(SYSTEM[0]['text'])} chars (cached); "
          f"user message chars: avg {sum(sizes) // len(sizes)}, max {max(sizes)}")
    print("schema bytes:", len(json.dumps(SCHEMA)))
