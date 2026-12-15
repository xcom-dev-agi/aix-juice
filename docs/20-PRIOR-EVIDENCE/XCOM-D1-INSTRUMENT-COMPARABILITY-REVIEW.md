
# XCOM-D1-INSTRUMENT-COMPARABILITY-REVIEW — MD-XXXIX Article 08

**Verdict: SAME-TASK-SET evaluation — NOT identical-instrument evaluation. Every dimension where the two arms differ is listed below with its measured value.**

## The two arms

| Dimension | Immediate arm (holdout-v2) | Retest arm (d1-retest-scorer.py) | Match? |
|---|---|---|---|
| Model identity | `qwen3.5:9b` (receipt `model` field) | `qwen3.5:9b-q4_K_M` (scorer `MODEL` const) | **NO — different tag; q4_K_M is a different quantisation build** |
| Model digest | not receipted (no ollama digest in holdout-v2 receipt) | not receipted | UNKNOWN both — cannot even prove same-digest-same-tag |
| Task-set identity | `holdout_sha 814706fa23fa6ed7…` (10 tasks) | scorer carries `instrument_sha 814706fa23fa6ed7` + loads `/tmp/gia-holdout-v2-tasks.json` | MATCH **at the identifier level** — but see Art 14: identifier ≠ bytes |
| Prompt construction | not preserved in receipt (results only) | scorer prompt: examples + "Write ONLY Python code… function `def rule(grid):`" | UNKNOWN for immediate arm (prompt lost), presumed differing |
| Program generation | program-generated (acc_prog 0.6) | same modality (generation → exec) | MATCH modality, UNKNOWN formatting |
| Training-example validation | `k2:train-mismatch` notes present → examples were validated | same task train pairs re-presented | MATCH at task level |
| Attempt counts | 6/10 with `k0:ok` (first-attempt OK), `k2` second-attempt notes → k≤2 | single generation attempt per task (`gen_solve` once) | **UNKNOWN→likely NO** (immediate arm allowed retries; scorer takes one shot) |
| Inference parameters | not receipted | `num_predict 800`, `think:false`, timeout 300s | UNKNOWN alignment |
| Grading semantics | exact grid equality via trained rule program | exact grid equality `ns["rule"](test_in) == test_out` | MATCH semantics, UNKNOWN immediate-arm mechanics |
| Resource accounting | absent both arms | absent | EQUAL absence (both UNKNOWN) |

## The load-bearing differences (1 and 7)

1. **Model identity mismatch is MEASURED, not inferred**: the immediate receipt literally says `qwen3.5:9b`, the scorer literally says `qwen3.5:9b-q4_K_M`. A retention ratio computed across a quantisation change conflates model drift with time drift. Even if `:9b` and `:9b-q4_K_M` were intended as the same lane, the receipt did not record a digest (Art 14 discipline) — **identity is not provable from either side**.
2. **Attempt counts likely differ**: the immediate arm's receipt carries `k2:` retry notes (up to 2 attempts on failed tasks) while the retest scorer generates exactly once. Under a one-shot retest, expected performance on hard tasks is lower *by construction* — a retention-reducing bias unrelated to memory.

## Conclusion (Art 08 exact language)

> **Same-task-set evaluation** — the 10 holdout tasks are the same materials at the identifier level.
> **Not identical-instrument evaluation** — model tag differs (quantisation), attempt policy likely differs, immediate-arm prompt/inference params are unrecoverable, and no digests were recorded on either side.

## Consequences for the endpoint

- The preregistered ratio (retest_correct/6) can be *computed* but its interpretation as a **pure retention** quantity is invalid under Art 09; it measures *retest performance under a changed instrument*.
- Any claim that survives must be phrased: "retest-arm performance relative to the immediate arm ratio, with the instrument deltas above labelled."
- To make FUTURE ratio runs interpretable: receipt model DIGEST + attempt policy + inference params on both arms (cheap; the scorer already writes a receipt — add fields).

---
*AGENT-AIX · 2026-12-13 · PROVEN · NOT CLAIMED.*
