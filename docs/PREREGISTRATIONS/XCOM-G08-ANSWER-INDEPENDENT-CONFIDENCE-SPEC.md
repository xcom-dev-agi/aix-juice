
# XCOM-G08-ANSWER-INDEPENDENT-CONFIDENCE-SPEC (Art 04 — V21)

**Directive basis:** V21 Art 04 (ingest sha16 b888f0494877cbb4) · **Status:** SPEC — STAGED, instrument requires preregistered GO.

## Taxonomy (accepted from Art 04 — five distinct classes)

| Class | Accesses expected answer E? | Deployable at inference? | Estate status |
|---|---|---|---|
| Verbal self-report | No | Yes | ❌ pinned 99-100 on flash lanes (negative-control) |
| Consensus agreement with selected answer | Partially (needs primary ans) | Only if the primary is itself available | evaluation-only |
| Token probability | No | Yes | ⚠ transport-N/A on Ollama 0.40.14 (feature-watch armed) |
| Empirical correctness propensity | **Yes** | **No — no oracle at inference** | measured; evaluation-time only (reconstructed construct, Art 03) |
| **Held-out correctness prediction** | **No** | **Yes** | **SPEC-ONLY — this document defines it** |

## Answer-independent instrument: held-out correctness prediction

**Principle.** The lane predicts its own correctness WITHOUT seeing the expected answer: two-phase
prompt where phase-1 answers the item, phase-2 asks ONLY "would a careful expert agree with the
answer you just gave? yes/no/uncertain + 0-100" — the graded quantity is phase-2's predicted
correctness vs later-scored phase-1 correctness. Ground truth E never enters the confidence computation.

**Protocol (freeze before any run).**
1. Bank: frozen CAL1 20 (sha16 fa0ec1ac96bd881c) — NOT stress-8.
2. Phase 1: greedy temp-0 primary answers (acc class 75-88%).
3. Phase 2: **hidden phase-1 answer re-presented as "candidate"** (no oracle leak, no confirmation
   framing), ask: `Confidence this candidate is correct: <0-100>`. think:false.
4. Grading: root-Brier (unbinned, per metric-recalculation v1 naming) of phase-2 conf vs scored
   phase-1 correctness; ECE_10bin as separate named field.
5. n=3 rounds, 20 items, single-shot per phase; fail-closed on empty (counted missing, never 0-conf — lesson:e517c04ba92d86f3).
6. Success criterion (preregistered): root_brier_unbinned ≤ 30% on ≥1 flash lane AND >2 distinct
   conf values AND **calibration direction** (mean conf on correct > mean conf on incorrect —
   discrimination, Art 06).
7. Anti-leak audit (Art 04): instrument asserts phase-2 prompt contains NO substring of E and no
   "correct answer" phrasing (automated check on every prompt string before send).

**Leakage rules (binding).**
- E appears ONLY in the scorer. Never in phase-2 prompts, never in sample-selection logic.
- Consensus/frequency instruments are EXCLUDED from "confidence" reporting; they may be reported
  as correctness-propensity diagnostics labeled as such (construct recon applies).

**Scientific status.** Zero entropy (pinned conf) does not establish correctness (Art 06);
consensus does not establish truth; this spec's instrument is the first estate design where the
deployability criterion (answer-independence) is met BY CONSTRUCTION. Pending controller GO.
