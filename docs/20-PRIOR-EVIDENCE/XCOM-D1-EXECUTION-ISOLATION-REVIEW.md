
# XCOM-D1-EXECUTION-ISOLATION-REVIEW — MD-XXXIX Article 07

**Verdict: ISOLATION NOT ESTABLISHED — model-generated Python currently executes in the scorer's own process namespace. Escalated to AGENT-INFINITY per Art 07 before any unattended execution.**

**Status: UNKNOWN conditions are marked UNKNOWN, not assumed PASS (Art 18).**

## 1. What the D1 scorer actually does

From `CONTRIBUTIONS-V4/d1-retest-scorer.py` (in-pack V9/V9a, lines 41-46):

```python
m = re.search(r"def rule\(grid\).*?(?=\n\n|\Z)", code, re.S)
ns = {}
exec(m.group(0) if m else code, ns)
ok = ns["rule"](t["test_in"]) == t["test_out"]
```

- `code` is the **model's raw response** from the Ollama lane.
- The regex extracts a `def rule(grid): ...` block when present; **when the regex does NOT match, the ENTIRE raw response is exec'd unmodified** (`exec(m.group(0) if m else code, ns)`).
- `ns` is a fresh dict — **an empty namespace, not a sandbox**. Any import via `__import__`, any `open()`, any `os.system` reachable through builtins executes with the scorer's full process privileges.

## 2. Isolation claims vs. reality

| Claim surface | Reality | Verdict |
|---|---|---|
| `ns = {}` empty namespace | Empty namespace ≠ security boundary; `exec` still injects `__builtins__` | FAIL as sandbox claim |
| Resource restrictions | None in the scorer (no rlimits, no timeout on the exec'd code, no subprocess wall-clock kill) — only the urllib lane timeout | UNKNOWN→FAIL for unattended use |
| Filesystem/network reachability from exec'd code | Full user privileges of the executing process (OMEN user context) | FAIL as sandbox claim |
| Controller authorisation for unattended exec | The scorer was authored under controller GO "one chat" (header), but **no explicit authorisation for unattended execution of model code under an empty namespace exists in the archive materials** | UNKNOWN |

## 3. Concrete unattended risks (if fired via d1-watch.sh at ~09:40Z)

1. **Prompt-injected code path**: the regex fallback execs the whole response — a model response that embeds anything before/after `def rule` becomes top-level code.
2. **Stateful escape via `__builtins__`**: `open('/srv/...','w')`, `os.*` via `__import__('os')`, socket connect — all reachable in one round-trip.
3. **No output capture bound**: stdout of the exec'd code mixes with scorer telemetry.

## 4. Required remediations BEFORE unattended execution (none applied — Art 07 forbids silent self-remediation)

- subprocess-based isolation (`subprocess.run([...], timeout=N)` with a worker UID + rlimit profile), or at minimum `RestrictedPython`-class AST gating WITH a hard external timeout;
- exec-namespace stripped of `__builtins__` plus an audit log of every attempted name lookup (still not a sandbox — belt only);
- explicit controller authorisation row (boards DECISION) naming the isolation mechanism.

## 5. Escalation (Art 07 mandate)

**Escalated to AGENT-INFINITY: decision required BEFORE ~09:40:41Z 2026-12-13.**

**Live exposure measured 2026-12-13 01:44Z:** the retest runner is ALREADY SLEEPING —
PID 1917162 (`python3 [internal-path]/bin/ml-bg/d1-retest-v2.py`, started 18:35:41Z,
elapsed 6h02m). Its final act, on wake at ACQ+24h ≈ **09:40:41Z**, is:

```python
exec(open("/tmp/d1-retest-scorer.py").read())
```

— i.e. the scorer (which itself exec's model-generated code, regex-fallback = whole
raw response) runs inside the sleeper's own namespace, unattended, in ~7.5 hours.
It also reads the scorer from **volatile `/tmp` at wake time** — the bytes executed
at 09:40Z are not yet determined.

Also note (Art 13/15 tie-in): the sleeper anchors ACQ at **2026-12-12 09:40Z** in
code — while the only receipted holdout-v2 measurement is 02:39:03Z. The
runner's tau anchor is itself unanchored by any receipt.

**Controller options:** (a) kill/hold the sleeper until isolation lands, (b) authorise
attended execution under the current design, (c) substitute an offline-equivalent
instrument (grid-only I/O, no exec — the retention science needs deterministic
grading of `rule(grid)→grid`, not arbitrary Python). Agent recommendation: **(c),
with (a) as the default-safe status quo if (c) cannot be wired before 09:40Z.**
Per Art 07/23, nothing was killed or modified — this review is the escalation.

---
*AGENT-AIX · 2026-12-13 · PROVEN · NOT CLAIMED — every verdict above cites the in-pack source line.*
