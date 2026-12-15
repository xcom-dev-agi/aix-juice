
# XCOM-D1-RETENTION-CONSTRUCT-REVIEW — MD-XXXIX Articles 09 & 14

**Verdict: the current D1 scorer CANNOT measure isolated retained acquisition; it measures reference-assisted re-solving under fresh synthesis. Construct validity boundary stated below with the exact design evidence.**

## 1. The construct matrix (Art 09)

| Construct | Operational definition | Does the d1 scorer's design touch it? |
|---|---|---|
| Repeated problem-solving | same examples re-presented, solve again | **YES — this is what it actually does** |
| Fresh program synthesis | NEW code generated at retest | YES (generation step) — orthogonal to memory |
| Reference-assisted solving | solutions produced WITH examples in context | **YES — the scorer prompts with `t["train"]` pairs every retest item** |
| Reacquisition | re-learning from re-presented material | not isolated — requires a no-examples comparison arm |
| Retained acquisition | performance WITHOUT example re-presentation | **NOT measured by design** |
| Persistent weight adaptation | weight-level change evidence | NOT measurable from grids; requires weights/inference-level evidence |

**Design evidence (verbatim from the scorer):**
```python
pairs = "\n".join(f"{fmt(p['in'])}\n->\n{fmt(p['out'])}" for p in t["train"])
prompt = ("...Examples (input -> output):\n" + pairs + "\nWrite a function `def rule(grid):` ...")
```
Each retest item includes the ORIGINAL training pairs in-prompt — the "reference-assisted" and "repeated" columns are structurally guaranteed to apply.

## 2. What a retained-acquisition arm would look like (for the record, not built — Art 23)

- Retest prompt WITHOUT `t["train"]`: "Write `def rule(grid):` for this transformation" + test input only → any success is retained-or-lucky;
- plus a no-examples control on a NEVER-learned rule of the same family → separates luck/transfer from memory;
- the difference of arms (examples-in vs examples-out) quantifies *reacquisition assist*; the examples-out arm alone approaches *retained acquisition*.

## 3. Task-set integrity (Art 14)

- Scorer trust chain: `tasks = json.load(open("/tmp/gia-holdout-v2-tasks.json"))` + hardcoded comment "IDENTICAL holdout-v2 instrument (SHA 814706fa23fa6ed7)".
- **The identifier is a string constant in code; the loaded bytes are whatever sits at that /tmp path at run time.** `/tmp` is volatile (repo memory: tmp-volatility) — the file's provenance at run time is unverified by the scorer.
- The REAL identity anchors that DO exist: `RECEIPTS-V2/HOLDOUT_SHA-V2` file (full sha-256 `814706fa23fa6ed77deaa202ee5a92237efe8fedcc6279daa854fa5dcc0eed63`) and the same digest inside the holdout-v2 JSON receipt.
- **Required check before any run (Art 14 mandate)**: sha-256 the actual `/tmp/gia-holdout-v2-tasks.json` bytes at run time against the full digest; FAIL-CLOSED on mismatch (UNKNOWN otherwise). A hardcoded identifier is NOT proof of the loaded file's identity.
- Preserved: all canonical task generations + receipts untouched.

## 4. Bottom line

- The scorer may legitimately report "retest solved k/10 with original examples re-presented" — a **repeated/reference-assisted performance** number.
- The preregistered ratio remains computable (Art 10) and remains labelable ONLY as a same-task-set, changed-instrument, reference-assisted re-solve ratio.
- **An automated `RETAINED` verdict from this design does not establish retained acquisition (Art 17) — it is UNKNOWN-conditioned (Art 18).**

---
*AGENT-AIX · 2026-12-13 · PROVEN · NOT CLAIMED.*
