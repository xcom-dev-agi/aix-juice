#!/usr/bin/env python3
"""X29-JUICE ladder runner (B/C/D/E) — one series, FLASH lane, 2026-12-15.

Arms (each n=6 ARC-AGI-1 public eval, pass@2 0.2/0.7, ~2k tokens each):
  B option-first contract          (X5 lever ported to grids)
  C contract + scaffold compression (X27: minimal scaffold, contract only)
  D think:true @160 budget          (X25 isotope control — matched budget)
  E combined stack                  (X28: contract + think + budget 400)

Prereg decision rule (frozen before first run):
  arm > arm-A reference (2/6 pass@2, 5/12 parse) → sauce transfers;
  arm ≈ reference → lever is qwen-specific (falsification entry);
  arm < reference → intervention harms (selection rule for router).
Total projected spend: ~8k tokens. Zero GPU. Zero local.
Spool: /tmp/x29-ladder-spool.log; receipts per arm under
/srv/data/xcom-science/x29-ladder-20261215/<arm>.json.
"""
import json
import pathlib
import re
import sys
import urllib.request

LANE = "XCOM_LANE_URL default http://127.0.0.1:11434"
MODEL = "glm-5.3-flash:cloud"
N = 6
ROOT = pathlib.Path("/srv/data/xcom-science/arc-agi-1-github/repo/data/evaluation")
OUT = pathlib.Path("/srv/data/xcom-science/x29-ladder-matched-20261215")
OUT.mkdir(exist_ok=True)
REF = {"pass2": 2, "parse": 5, "of": 12}   # arm-A frozen reference

def say(m): print(m, flush=True)

def generate(prompt, temperature, max_tokens=2048, think=False):
    body = json.dumps({
        "model": MODEL, "stream": False, "think": think,
        "messages": [{"role": "user", "content": prompt}],
        "options": {"temperature": temperature,
                    "num_predict": max_tokens},
    }).encode()
    req = urllib.request.Request(f"{LANE}/api/chat", data=body,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1800) as r:
        data = json.load(r)
    msg = data.get("message") or {}
    return (msg.get("content") or "", msg.get("thinking") or "",
            data.get("done_reason"))

def unit_ratio_check(numer_len, denom_tokens, label=""):
    """REC-1 UNIT-CONVERSION LINT (measure-then-package doctrine, 2026-12-15).
    Third 'unit confusion' class this quarter: budget-gate compared
    len(think) CHARS against BUDGET TOKENS and fired a HARD abort at 75k
    chars (~19k tokens) inside a 32k-token window. This check is MANDATORY
    anywhere a len()/BUDGET-style comparison appears. Returns (ok, approx).
    Rule: chars and tokens are different units — always divide by an
    explicit CHARS_PER_TOKEN factor (default 4, measured glm-flash ~3.5-4).
    5-line check; call it before any gate decision. Never pass raw
    chars/number-of-tokens without this.
    """
    CHARS_PER_TOKEN = 4
    approx_tokens = numer_len / CHARS_PER_TOKEN
    ratio = approx_tokens / denom_tokens if denom_tokens else float("inf")
    return (ratio <= 1.0, ratio)


def parse_grid(text):
    # v2 (2026-12-15): raw_decode scan from every '[' — the row-regex class
    # (\[[^\[\]]*\]) can only capture INNERMOST rows (list of ints) and then
    # fails the nested-shape check; a true nested grid after "Answer:" was
    # therefore always "not-grid". raw_decode from every '[' position parses
    # whichever balanced array starts there, longest-first candidates = the
    # whole text, then each '[' scan. (bug class: measure-then-package —
    # X29 ladder v1 receipts 0/12 are invalid; see receipts v2)
    cands = (text.strip(),)
    starts = [m.start() for m in re.finditer(r"\[", text)]
    dec = json.JSONDecoder()
    for i in starts:
        try:
            d, _ = dec.raw_decode(text[i:])
        except ValueError:
            continue
        cands += (d,)
    for cand in cands:
        if isinstance(cand, (str, int, float, bool)):
            continue
        if isinstance(cand, dict) and isinstance(cand.get("grid"), list):
            cand = cand["grid"]
        if (isinstance(cand, list) and cand and all(
                isinstance(r, list) and all(isinstance(c, int) for c in r)
                for r in cand)):
            return cand, "ok"
    return None, "not-grid"

def scaffold(task, minimal=False):
    pairs = "\n".join(json.dumps({"input": p["input"], "output": p["output"]},
                                 separators=(",", ":")) for p in task["train"])
    test = json.dumps({"input": task["test"][0]["input"]}, separators=(",", ":"))
    if minimal:
        return f"TRAINING:\n{pairs}\nTEST:\n{test}"
    return f"TRAINING PAIRS (input,output):\n{pairs}\nTEST (input):\n{test}"

PROMPTS = {
    # ONE-LINE TEMPLATES (measured 2026-12-15: glm-flash on /api/generate
    # DROPS scaffold content after newlines — the think:"no training pairs"
    # class; the single-line probe returned a CORRECT grid). X-series parse-
    # surface lesson at the transport layer: constrain PARSING, not gen.
    "B": lambda t: ("SOLVE: given training example(s) with input/output grids,"
        " infer the transformation and complete the test input. "
        + scaffold(t, minimal=True).replace("\n", " ")
        + " CONTRACT: first chars = Answer: then the output grid as a JSON"
          " array of int arrays only. No other text."),
    "C": lambda t: ("TASK: " + scaffold(t, minimal=True).replace("\n", " ")
        + " Respond: Answer: <grid as JSON int arrays>. No other text."),
    "D": lambda t: ("SOLVE: " + scaffold(t, minimal=True).replace("\n", " ")
        + " Reason step-by-step internally, then give the output grid as a"
          " JSON array of int arrays."),
    "E": lambda t: ("TASK: " + scaffold(t, minimal=True).replace("\n", " ")
        + " CONTRACT: output Answer: <grid as JSON int arrays>. No other text."),
}
BUDGET = {"B": 32768, "C": 32768, "D": 32768, "E": 32768}  # v2 2026-12-15 (controller directive: best results, no artificial budget) — 16k window hard-aborted arm B on a 45k-char think task; 32k removes the ceiling
THINK  = {"B": False, "C": False, "D": True, "E": True}  # D/E think:true with no ceiling (combined stack per arm table)

def run_arm(arm):
    files = sorted(ROOT.glob("*.json"))[:N]
    p1 = p2 = parse_ok = shape_ok = total = 0
    gates = []
    rows = []
    for path in files:
        task = json.loads(path.read_text())
        expected = task["test"][0]["output"]
        eshape = [len(expected), len(expected[0]) if expected else 0]
        outcome = []
        for t in (0.2, 0.7):
            total += 1
            resp, think, done = generate(PROMPTS[arm](task), t,
                                         BUDGET[arm], THINK[arm])  # 32k-window: best-results mode (v3)
            # REC-1: mandatory unit lint before any ratio gate (see lint docstring).
            if done == "length":
                lint_ok, approx = unit_ratio_check(len(think), BUDGET[arm], f"{arm}/{path.name}")
                if lint_ok:
                    say(f"UNIT-LINT ok: {arm} {path.name} think~{approx:.0f}tok of {BUDGET[arm]}")
            # SOFT-HARD BUDGET GATE (controller rec #3): near-limit runs
            # yield PARTIAL data (soft) instead of clean rc=4 on the first
            # marginal task; only a true generation-failure aborts (hard).
            if done == "length" and not resp.strip():
                # v3 (2026-12-15): NO hard-abort. v1/v2 fired HARD on a unit
                # mismatch: ratio = len(think)/BUDGET is chars over TOKENS
                # (75934 chars ≈ ~19k tokens inside a 32k window, fired
                # ratio=2.32). Controller directive: no artificial budgets,
                # best results → record the event, keep the arm running.
                think_ratio = len(think) / (BUDGET[arm] * 4)  # approx chars≈4 tokens
                gate = {"gate": "BUDGET_EVENT", "arm": arm, "task": path.name,
                        "think_len": len(think), "budget": BUDGET[arm],
                        "ratio": round(think_ratio, 3), "severity": None}
                if think_ratio > 0.95:
                    gate["severity"] = "THINK-LONG (recorded, non-aborting)"
                else:
                    gate["severity"] = "SOFT-WARN"
                gates.append(gate)
                say(f"BUDGET-GATE {gate['severity']}: {arm} {path.name} "
                    f"think={len(think)} ratio={think_ratio:.2f} (partial kept)")
            grid, status = parse_grid(resp) if resp.strip() else parse_grid(think)
            ok = status == "ok" and grid == expected
            gshape = status == "ok" and grid and [len(grid), len(grid[0])] == eshape
            parse_ok += status == "ok"
            shape_ok += gshape
            outcome.append({"temperature": t, "status": status, "exact": ok,
                            "shape": gshape, "done_reason": done, "max_tokens": BUDGET[arm], "prompt_tokens_est": len(PROMPTS[arm](task)),
                            # REC-3 raw provenance (2026-12-15): first 500 chars of
                            # content AND thinking kept in the receipt — the v1
                            # extractor bug (0/12 parse on a CORRECT grid) was
                            # only diagnosable because the call was re-run;
                            # raw-in-receipt makes such bugs visible at receipt time.
                            "content_head": resp[:500],
                            "thinking_head": think[:500]})
        any_pass2 = any(o["exact"] for o in outcome)
        p1 += outcome[0]["exact"]
        p2 += any_pass2
        rows.append({"task": path.name, "pass2": any_pass2, "attempts": outcome})
        say(f"{arm} {path.name} p2={any_pass2} parse={outcome[0]['status']}")
    rec = {"arm": arm, "model": MODEL, "n": N, "budget": BUDGET[arm],
           "think": THINK[arm], "pass1": p1, "pass2": p2,
           "parse_ok": parse_ok, "shape_ok": shape_ok, "rows": rows,
           "budget_events": gates,
           "delta_vs_ref": {"pass2": p2 - REF["pass2"],
                            "parse": parse_ok - REF["parse"]}}
    (OUT / f"{arm}.json").write_text(json.dumps(rec, indent=2) + "\n")
    say(f"{arm}-verdict: pass@1={p1} pass@2={p2} parse={parse_ok}/{total} "
        f"shape={shape_ok}/{total}  (ref A: pass2=2 parse=5)")
    return rec

if MODEL not in [m["name"] for m in json.load(
        urllib.request.urlopen(f"{LANE}/api/tags", timeout=10))["models"]]:
    say("lane-fail")
    sys.exit(3)
say(f"lane-ok: {MODEL} — X29-JUICE ladder B/C/D/E, ref arm-A pass2=2 parse=5")
arms = sys.argv[1].upper().split(",") if len(sys.argv) > 1 else ["B", "C", "D", "E"]
serial = {a: run_arm(a) for a in arms}
say("MATRIX: " + json.dumps(
    {a: {"pass2": r["pass2"], "parse": r["parse_ok"]} for a, r in serial.items()}))
say("RC=0")
