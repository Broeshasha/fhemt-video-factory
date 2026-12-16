"""Run the FULL script batch (Message Batches API) with live spend tracking and a credit floor.

  python scripts/batch_run.py check   -> re-run the 2 pilot scripts in the new format, validate (stop if they fail)
  python scripts/batch_run.py run     -> the full batch in waves (resumes where it stopped)
  python scripts/batch_run.py all     -> check, and if both pass, run
Needs ANTHROPIC_API_KEY (set only for this process by run_batch.ps1 from a hidden prompt; never printed or saved) and
FHEMT_START_CREDIT (the API credit in $ at the start, typed by the founder). Stops when credit left would go under
FLOOR ($25). State: full/state.json (safe to re-run after a crash: open batches are collected, done jobs skipped).
"""
import json
import os
import sys
import time
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_full as G  # noqa: E402
import report_full as R  # noqa: E402
from validate import validate  # noqa: E402

FULL = G.FULL
STATE = FULL / "state.json"
FLOOR = float(os.environ.get("FHEMT_FLOOR", "25"))
SAFETY = 2.0           # extra $ kept above the floor (our cost estimate vs. the real bill)
WAVE_MAX = 250
POLL_S = 60
CHECK_IDS = ["KEY-3004-M-EXP-07", "MKT-BAC30-2021-S2-E2-Q3"]  # pilot KEY-M-EXP-07 + MKT-BAC30-2021-S2-E2-Q3
# first guess of $ per script (batch price), from the pilot x 1.5; replaced by the real average once known
EST = {"chapter": 0.17, "key_idea": 0.10, "mistake": 0.07}
EST_MKT = 0.07
LOG = FULL / "run.log"


def log(*a):
    line = time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a)
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def keep_awake():
    try:
        import ctypes
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | 0x00000001)  # ES_CONTINUOUS | ES_SYSTEM_REQUIRED
    except Exception:
        pass


# ------------------------------------------------------------------ state
def load_state(plan):
    if STATE.exists():
        st = json.loads(STATE.read_text(encoding="utf-8"))
    else:
        st = {"spent": 0.0, "jobs": {}, "batches": [], "stopped": None, "costs": {}}
    for j in plan:
        st["jobs"].setdefault(j["id"], {"status": "pending", "attempts": 0})
    if os.environ.get("FHEMT_START_CREDIT"):
        new = float(os.environ["FHEMT_START_CREDIT"])
        if st.get("start_credit") is None:
            st["start_credit"] = new
        elif abs(new - (st["start_credit"] - st["spent"])) > 0.5:
            # a re-run: the founder typed the credit he sees NOW -> re-base so spent stays the real total
            st["start_credit"] = new + st["spent"]
    st["stopped"] = None
    return st


def save_state(st):
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(STATE)


def left(st):
    return st["start_credit"] - st["spent"]


def est_cost(st, kind):
    real = st["costs"].get(kind)
    if real and real["n"] >= 5:
        return 1.2 * real["usd"] / real["n"]
    return EST.get(kind, EST_MKT)


# ------------------------------------------------------------------ one result
def handle(st, job, msg, attempt, batch, error=None):
    """msg = message dict (model_dump) or None with error. Returns 'done' | 'requeue' | 'failed' | 'credit'."""
    jid, js = job["id"], st["jobs"][job["id"]]
    js["attempts"] = attempt
    if error is not None:
        txt = json.dumps(error)[:400]
        if "credit" in txt.lower() and "balance" in txt.lower():
            js["status"] = "pending"
            st["stopped"] = "the API said the credit balance is too low"
            return "credit"
        fails = [f"api: {txt}"]
    else:
        usd = G.cost_of(msg["usage"], batch=batch)
        st["spent"] = round(st["spent"] + usd, 6)
        c = st["costs"].setdefault(job["kind"], {"n": 0, "usd": 0.0})
        c["n"] += 1
        c["usd"] = round(c["usd"] + usd, 6)
        fails = []
        if msg["stop_reason"] != "end_turn":
            fails = [f"api: stop_reason {msg['stop_reason']} (the answer was cut or refused)"]
        else:
            try:
                text = next(b["text"] for b in msg["content"] if b["type"] == "text")
                script = json.loads(text)
                pack = G.load_pack(jid)
                v = validate(script, job, pack)
                fails = v["fails"]
                rec = {"id": jid, "job": job, "model": msg.get("model"), "attempt": attempt, "script": script,
                       "checks": v, "usage": msg["usage"], "cost_usd": usd, "batch_price": batch}
                (FULL / "attempts" / f"{jid}.json").write_text(json.dumps({**rec, "fails": fails}, ensure_ascii=False, indent=1), encoding="utf-8")
                if not fails:
                    (FULL / "scripts" / f"{jid}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
                    js.update(status="done", fails=[])
                    return "done"
            except Exception as ex:
                fails = [f"api: answer is not valid script JSON ({type(ex).__name__}: {str(ex)[:150]})"]
    js["fails"] = fails
    if attempt < 2:
        js["status"] = "requeue"
        return "requeue"
    js["status"] = "failed"
    return "failed"


# ------------------------------------------------------------------ API calls
def client():
    import anthropic
    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("No key in this process. Start run_batch.ps1 (it asks for the key at a hidden prompt).")
    return anthropic.Anthropic(max_retries=4)


def sync_call(cl, params):
    """One normal (non-batch) request, streamed. Also warms the 1-hour prompt cache before a batch."""
    p = dict(params)
    body = {k: p.pop(k) for k in ("thinking", "output_config")}
    with cl.messages.stream(**p, extra_body=body) as s:
        return s.get_final_message().model_dump(mode="json")


def feedback_of(st, jid):
    js = st["jobs"][jid]
    return js.get("fails") if js["status"] == "requeue" else None


def run_sync(cl, st, job):
    attempt = st["jobs"][job["id"]]["attempts"] + 1
    params = G.params_for(G.load_pack(job["id"]), feedback_of(st, job["id"]))
    try:
        msg = sync_call(cl, params)
        res = handle(st, job, msg, attempt, batch=False)
        u = msg["usage"]
        log(f"  {job['id']}: {res} · cache read {u.get('cache_read_input_tokens')} write "
            f"{u.get('cache_creation_input_tokens')} · out {u.get('output_tokens')} · spent ${st['spent']:.2f}, left ≈ ${left(st):.2f}")
    except Exception as ex:
        err = {"type": type(ex).__name__, "message": str(ex)[:300]}
        res = handle(st, job, None, attempt, batch=False, error=err)
        log(f"  {job['id']}: {res} ({err['type']}: {err['message'][:150]})")
    if res in ("requeue", "failed"):
        log("    why:", "; ".join(st["jobs"][job["id"]].get("fails", []))[:600])
    save_state(st)
    return res


def collect(cl, st, b, plan_by_id):
    """Wait for a batch to end, then handle every result."""
    while True:
        try:
            info = cl.messages.batches.retrieve(b["id"])
        except Exception as ex:
            log("  (network hiccup while polling, retrying)", type(ex).__name__)
            time.sleep(POLL_S)
            continue
        rc = info.request_counts
        if info.processing_status == "ended":
            break
        log(f"  batch {b['id'][-8:]}: processing {rc.processing}, done {rc.succeeded + rc.errored + rc.expired + rc.canceled}"
            f" of {len(b['jobs'])} · spent so far ${st['spent']:.2f}")
        time.sleep(POLL_S)
    counts = {"done": 0, "requeue": 0, "failed": 0, "credit": 0}
    seen = set()
    for r in cl.messages.batches.results(b["id"]):
        d = r.model_dump(mode="json")
        jid = d["custom_id"]
        seen.add(jid)
        job = plan_by_id[jid]
        attempt = b["attempts"][jid]
        if d["result"]["type"] == "succeeded":
            res = handle(st, job, d["result"]["message"], attempt, batch=True)
        else:
            res = handle(st, job, None, attempt, batch=True, error=d["result"].get("error") or d["result"]["type"])
        counts[res] += 1
    for jid in b["jobs"]:
        if jid not in seen:  # should not happen; treat as not sent
            st["jobs"][jid]["status"] = "pending"
    b["collected"] = True
    save_state(st)
    log(f"  batch {b['id'][-8:]} collected: {counts} · spent ${st['spent']:.2f}, left ≈ ${left(st):.2f}")
    return counts


def publish(st, plan, note):
    try:
        R.write_all(st, plan)
        log("  saved to the content repo:", R.commit_push(f"Video scripts: {note}"))
    except Exception as ex:
        log("  could not save / commit:", type(ex).__name__, str(ex)[:300])


# ------------------------------------------------------------------ phases
def check(cl, st, plan):
    by_id = {j["id"]: j for j in plan}
    log("CHECK: re-running the 2 pilot scripts in the new format:", ", ".join(CHECK_IDS))
    for jid in CHECK_IDS:
        if st["jobs"][jid]["status"] == "done":
            log(f"  {jid}: already passed")
            continue
        st["jobs"][jid]["status"] = "requeue" if st["jobs"][jid]["attempts"] == 1 else "pending"
        while st["jobs"][jid]["status"] in ("pending", "requeue"):
            if left(st) < FLOOR + SAFETY:
                st["stopped"] = "credit floor reached during the check"
                return False
            res = run_sync(cl, st, by_id[jid])
            if res == "credit":
                return False
    ok = all(st["jobs"][j]["status"] == "done" for j in CHECK_IDS)
    log("CHECK RESULT:", "BOTH PASS -> GO BATCH" if ok else "FAILED -> stopping (see full/run.log)")
    if not ok:
        st["stopped"] = "the 2 check scripts did not pass"
    save_state(st)
    return ok


def run(cl, st, plan):
    by_id = {j["id"]: j for j in plan}
    for b in st["batches"]:  # resume a batch that was sent before a crash
        if not b.get("collected"):
            log("Resuming open batch", b["id"])
            collect(cl, st, b, by_id)
            publish(st, plan, "resumed batch")
    wave_no = len(st["batches"])
    while not st.get("stopped"):
        todo = [j for j in plan if st["jobs"][j["id"]]["status"] == "requeue"] + \
               [j for j in plan if st["jobs"][j["id"]]["status"] == "pending"]
        if not todo:
            break
        room = left(st) - FLOOR - SAFETY
        wave, cost = [], 0.0
        for j in todo:
            c = est_cost(st, j["kind"])
            if cost + c > room or len(wave) >= WAVE_MAX:
                break
            wave.append(j)
            cost += c
        if not wave:
            st["stopped"] = f"the credit left (≈ ${left(st):.2f}) is at the ${FLOOR:.0f} floor"
            break
        wave_no += 1
        log(f"WAVE {wave_no}: {len(wave)} scripts (estimated ${cost:.2f}); credit left ≈ ${left(st):.2f}; "
            f"still to do after this wave: {len(todo) - len(wave)}")
        # 1) warm the 1-hour cache with the first job (a normal request), 2) send the rest as one batch
        first, rest = wave[0], wave[1:]
        if run_sync(cl, st, first) == "credit":
            break
        if not rest:
            continue
        attempts = {j["id"]: st["jobs"][j["id"]]["attempts"] + 1 for j in rest}
        reqs = [{"custom_id": j["id"], "params": G.params_for(G.load_pack(j["id"]), feedback_of(st, j["id"]))} for j in rest]
        try:
            batch = cl.messages.batches.create(requests=reqs)
        except Exception as ex:
            msg = str(ex)
            log("  could not send the batch:", type(ex).__name__, msg[:300])
            if "credit" in msg.lower():
                st["stopped"] = "the API said the credit balance is too low"
            else:
                st["stopped"] = f"the batch could not be sent ({type(ex).__name__})"
            break
        for j in rest:
            st["jobs"][j["id"]]["status"] = "sent"
        b = {"id": batch.id, "jobs": [j["id"] for j in rest], "attempts": attempts, "collected": False,
             "sent_at": time.strftime("%Y-%m-%d %H:%M")}
        st["batches"].append(b)
        save_state(st)
        log(f"  batch sent: {batch.id} ({len(rest)} requests). Waiting — usually under an hour.")
        counts = collect(cl, st, b, by_id)
        publish(st, plan, f"wave {wave_no} ({counts['done']} new scripts)")
        if counts["credit"]:
            break
    save_state(st)


def main(cmd):
    keep_awake()
    for d in ("scripts", "attempts"):
        (FULL / d).mkdir(exist_ok=True)
    plan = G.load_plan()
    st = load_state(plan)
    if st.get("start_credit") is None:
        sys.exit("No start credit. Start run_batch.ps1 (it asks how much API credit you have).")
    save_state(st)
    log(f"START {cmd}: {len(plan)} jobs, credit at start ${st['start_credit']:.2f}, spent so far ${st['spent']:.2f}, "
        f"floor ${FLOOR:.0f}")
    cl = client()
    try:
        ok = True
        if cmd in ("check", "all"):
            ok = check(cl, st, plan)
        if ok and cmd in ("run", "all"):
            run(cl, st, plan)
    except KeyboardInterrupt:
        st["stopped"] = "stopped by hand (Ctrl+C); run run_batch.ps1 again to continue"
    except Exception as ex:
        st["stopped"] = f"unexpected error {type(ex).__name__}: {str(ex)[:200]} (run run_batch.ps1 again to continue)"
        log(traceback.format_exc())
    finally:
        save_state(st)
        publish(st, plan, "final report" if not st.get("stopped") else f"stopped: {st['stopped'][:60]}")
        done = sum(1 for s in st["jobs"].values() if s["status"] == "done")
        log(f"END: {done} scripts done, spent ${st['spent']:.2f}, credit left ≈ ${left(st):.2f}."
            + (f" Stopped: {st['stopped']}" if st.get("stopped") else ""))
        log("Morning report: C:\\kampuslink-content\\video_scripts\\MORNING_REPORT.md")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "all")
