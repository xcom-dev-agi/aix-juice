#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-XCOM-Proprietary
# arc-solver-v1.py — SOLVER (Arc isolation spec §2 conformant, Review XXXVI Art 04/05)
# ISOLATION CONTRACT:
#   - Sees train pairs (in+out) + test INPUT only. NEVER reads te["output"].
#   - Token budget derived ONLY from train-pair stats.
#   - Predictions written to frozen predictions.jsonl BEFORE any evaluator contact.
# Lane via env XCOM_LLM_ENDPOINT (scrubbed: no estate endpoints in public pack).
# Bank layout: tasks/ dir of official ARC task JSON (id may map names externally).
import json, urllib.request, time, os, sys, hashlib

WS = os.path.dirname(os.path.abspath(__file__))
TASKS = os.path.join(WS, "tasks")
MANIFEST = json.load(open(os.path.join(WS, "arc-bank-pinned-20.json")))
L = os.environ.get("XCOM_LLM_ENDPOINT", "http://localhost:11434/api/chat")
MODEL = os.environ.get("XCOM_LLM_MODEL", "glm-5.3-flash:cloud")
OUT = os.path.join(WS, "predictions.jsonl")

def train_stats():
    sizes = []
    for name in MANIFEST["tasks"]:
        p = os.path.join(TASKS, name)
        t = json.load(open(p))
        for pair in t["train"][:1]:
            o = pair["output"]
            if o and isinstance(o[0], list): sizes.append(sum(len(r) for r in o) + len(o) * 8)
    return max(sizes) if sizes else 200

def budget_from_train(stat):
    return min(4000, int(stat * 2.5) + 64)   # train-derived ONLY (spec §2.2)

def ask(prompt, budget, timeout=300):
    body = json.dumps({"model": MODEL, "messages": [{"role": "user", "content": prompt}],
                       "stream": False, "options": {"num_predict": budget, "temperature": 0.2}}).encode()
    req = urllib.request.Request(L, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        d = json.loads(r.read())
    m = d.get("message", {})
    return (m.get("content") or m.get("thinking") or "").strip()

def gstr(g):
    return "\n".join("|".join(str(c) for c in row) for row in g)

def main():
    stat = train_stats()
    bud = budget_from_train(stat)
    fh = open(OUT, "w")
    wall0 = time.time(); tokens = 0; n = 0
    for name in MANIFEST["tasks"]:
        p = os.path.join(TASKS, name)
        if not os.path.isfile(p):
            fh.write(json.dumps({"task": name, "obs": "bank-file-missing"}) + "\n"); continue
        t = json.load(open(p))
        tr, te = t["train"][0], t["test"][0]
        tin = te["input"]                                # INPUT ONLY — no output access
        er_tok = len(tin) if tin else 3                  # solver may size output rows? NO —
        # spec: model chooses rows; we declare FORMAT only
        prompt = (
            "You are solving an ARC-AGI puzzle. Train pairs:\n"
            + "\n".join(f"IN:\n{gstr(pair['input'])}\nOUT:\n{gstr(pair['output'])}" for pair in t["train"])
            + f"\n\nTEST input:\n{gstr(tin)}\n\n"
            + f"Produce the output grid in the same |-delimited format. "
            + f"Rows separated by newline. Cell values 0-9. Output ONLY the grid, no commentary.\n"
        )
        dt0 = time.time()
        try:
            resp = ask(prompt, bud)
            obs = "ok" if resp else "empty"
        except Exception as e:
            resp = ""; obs = f"transport_error:{type(e).__name__}"
        dt = round(time.time() - dt0, 1)
        tokens += len(prompt) // 4   # estimation; evaluator reports separately
        # freeze prediction (evaluator parses structure, solver never scores)
        fh.write(json.dumps({"task": name, "pred_raw": resp[-2000:], "obs": obs, "dt_s": dt,
                             "budget": bud, "train_stat": stat, "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
                            ensure_ascii=False) + "\n")
        fh.flush()
        n += 1
        if os.environ.get("XCOM_QUIET") != "1":
            print(f"  {name[:14]} ({obs}, {dt}s)", flush=True)
    fh.close()
    pred_digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()[:16]
    meta = {"solver": "arc-solver-v1", "model": MODEL, "endpoint": "env-provided", "bank": "pinned-20",
            "budget_rule": "train-derived", "budget": bud, "tasks": n, "tokens_est": tokens,
            "wall_s": round(time.time() - wall0, 1), "predictions_sha16": pred_digest,
            "isolation": "solver saw test INPUT only; predictions frozen pre-evaluation"}
    json.dump(meta, open(os.path.join(WS, "solver-meta.json"), "w"), indent=1)
    print(f"SOLVER-DONE {pred_digest} tasks={n} wall={meta['wall_s']}s")

if __name__ == "__main__":
    sys.exit(main())
