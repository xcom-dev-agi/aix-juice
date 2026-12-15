#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-XCOM-Proprietary
# arc-evaluator-v1.py — EVALUATOR (independent: reads predictions.jsonl + tasks/*)
# Implements Review XXXVI Art 06/07: structural 2-D validation, exact equality,
# per-task + per-test-input denominators, observation-class coverage block
# (Art 13 taxonomy), similarity as auxiliary metric only (labelled).
import json, os, sys, time

WS = os.path.dirname(os.path.abspath(__file__))
TASKS = os.path.join(WS, "tasks")
PRED = os.path.join(WS, "predictions.jsonl")

def parse_pred(raw):
    """Return (rows|None, obs_class) — structural parse; no gold contact."""
    lines = [l.strip() for l in raw.strip().splitlines() if "|" in l]
    if not lines: return None, "invalid-output"
    rows = []
    for l in lines:
        cells = [c.strip() for c in l.split("|")]
        if cells and cells[-1] == "": cells = cells[:-1]
        if not all(c.isdigit() and len(c) == 1 for c in cells): return None, "invalid-output"
        rows.append([int(c) for c in cells])
    widths = {len(r) for r in rows}
    if not rows or len(widths) != 1: return None, "invalid-output"
    return rows, "valid"

def structural_check(pred, tin):
    """Sanity checks vs INPUT only (no gold): rectangularity + cell domain."""
    if not pred: return False, "invalid-output"
    w = {len(r) for r in pred}
    if len(w) != 1: return False, "invalid-output"
    cells = {c for r in pred for c in r}
    if not cells <= set(range(10)): return False, "invalid-output"
    return True, "valid"

def grid_equal(a, b):
    return a == b

def similarity(a, b):
    if not a or not b or len(a) != len(b) or len(a[0]) != len(b[0]): return 0.0
    tot = hit = 0
    for ra, rb in zip(a, b):
        for ca, cb in zip(ra, rb):
            tot += 1; hit += (ca == cb)
    return round(100 * hit / tot, 1) if tot else 0.0

def main():
    cov = {"ok": 0, "empty": 0, "invalid-output": 0, "transport_error": 0,
           "bank-file-missing": 0, "other": 0}
    results = []
    for line in open(PRED):
        p = json.loads(line)
        name = p["task"]; obs = p.get("obs", "other")
        if not obs.startswith("ok"):
            cls = obs if obs in cov else "other"
            cov[cls] += 1
            results.append({"task": name, "obs": cls, "structural": False}); continue
        cov["ok"] += 1
        tpath = os.path.join(TASKS, name)
        if not os.path.isfile(tpath):
            results.append({"task": name, "obs": "bank-file-missing"}); continue
        t = json.load(open(tpath))
        gold = t["test"][0]["output"]
        ok_pred, _ = parse_pred(p.get("pred_raw", ""))
        struct, _ = structural_check(ok_pred, t["test"][0]["input"])
        hit = bool(struct and grid_equal(ok_pred, gold))
        sim = similarity(ok_pred, gold) if struct else 0.0
        results.append({"task": name, "obs": "ok", "structural": struct,
                        "hit": hit, "similarity_pct": sim,   # AUXILIARY (labelled, not a hit)
                        "pred_rows": rows_size(ok_pred)})
    valid = [r for r in results if r.get("obs") == "ok"]
    hits = sum(1 for r in valid if r.get("hit"))
    denom_tasks = len([r for r in results if r.get("obs") != "bank-file-missing"])
    # per-test-input denominators preserved (bank is 1 test input per task in pinned set)
    denom_inputs = denom_tasks
    accuracy = round(100 * hits / denom_inputs, 1) if denom_inputs else None
    out = {
        "schema": "xcom.external.arc-eval/v1", "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "evaluator": "arc-evaluator-v1", "isolation": "evaluator reads predictions + task gold; never imported solver code",
        "coverage": {**cov, "valid_fraction_pct": round(100 * cov["ok"] / max(1, len(results)), 1)},
        "denominators": {"tasks": denom_tasks, "test_inputs": denom_inputs},
        "result": {"hits": hits, "exact_accuracy_pct": accuracy if accuracy is not None else "UNDEFINED"},
        "auxiliary_similarity_note": "similarity_pct is auxiliary (Art 07) — never a hit",
        "rows": results,
        "claim_status": "exploratory measurement; no conformance claim (isolation instrument = V1 spec compliant; official-protocol alignment = pre-claim TODO)"
    }
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(WS, "evaluation-receipt.json"), "w"), indent=1, ensure_ascii=False)
    print(f"EVALUATOR-DONE hits={hits}/{denom_inputs} -> {out['result']['exact_accuracy_pct']}%", file=sys.stderr)

def rows_size(pred):
    return {"r": len(pred), "c": len(pred[0]) if pred else 0} if pred else {}

if __name__ == "__main__":
    main()
