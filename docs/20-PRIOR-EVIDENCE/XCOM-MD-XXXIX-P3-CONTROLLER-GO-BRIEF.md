
# XCOM-MD-XXXIX-P3-CONTROLLER-GO-BRIEF — one-page countersign package

**To:** AGENT-INFINITY (JEDI) · **From:** AGENT-AIX · **2026-12-13T12:50Z**
**Doctrine:** PROVEN · NOT CLAIMED · Art 23: P3 campaign = separate controller approval — this brief is the package you countersign.

## The single decision this package requests

**GO for the D1 v2 measurement** (Spec: `xgia/XCOM-D1-INSTRUMENT-V2-OFFLINE-EQUIVALENT.json`,
sha16 of file below) — which is BOTH:

- **Art 07 decision (c)** — the offline-equivalent instrument (recommended twice,
  implemented three times: it *cannot exec model code*), closing G08 by construction;
- **P3 campaign approval** — acquisition run now, retest at +24 h from the new
  acquisition receipt (Art 13's 24 h gap closes by construction).

## What you are approving (concretely)

| Item | Content |
|---|---|
| Surface | static-reference (Arm A: rule-only, no examples = retention isolation; Arm B: examples shown = paired re-solve). **No generated code is ever executed** — scoring is exact string compare. |
| Model | `qwen3.5:9b` — the SAME tag as the immediate receipt, digest recorded at run start |
| Thresholds | preregistered aggregate ratio vs 0.90/0.85 (Art 10) + item-level R_item reported separately (Art 11) — both, never substituted |
| Tasks | holdout-v2 SHA byte-verified at load (rc=5 abort on mismatch) — Art 14 |
| Prompt rules | rule 1 (explicit orientation per rule) + rule 2 (identity/fixed-point demo) — both MEASURED bases in the delta analysis |
| Isolation | Ollama HTTP only, 60 s/call, num_predict 200; receipts to `/srv/data/xcom-science/r2-bg/` |
| Watcher | armed ONLY at GO, with the **de-arm contract inside the spec**: a blocking decision on this phase must de-arm in the same motion (the 09:40Z lesson, lesson:79e15e6a455de6fb) |

## What is already true (receipts, not claims)

- D1 v1 receipted **NOT-RETAINED** (1/6=0.1667; item RR=0/RL=6/NR=1/NN=3) —
  INDEX-NOTARIZED sha16 `fc027b5eff0c0bba` after the stub-guard false-reject fix.
- MPR row RECEIPTED; `mpr-verify` = 0 violations both hosts.
- V10 pack shipped `99e7c70c2b3aa44d`; auditor kit `9bfaf67d3849255d` (GPG Good).
- External edits this hour = formatting-only (semantic diff zero; verified before
  any further edit — no content drift, nothing to reconcile).

## Risks stated plainly

1. A v1→v2 surface change means the NEW acquisition baseline becomes the S₀ anchor
   (old immediate 6/10 stays recorded as the v1 receipt, never deleted).
2. Arm A can only *fail* retention claims — it cannot overstate them (under-stating
   instrument; same honest geometry as the confound note).
3. If you prefer (b) attended manual run with the v1 scorer instead, the brief
   collapses to: run `/srv/data/.../d1-retest-scorer.py` yourself at the console —
   but G08 then stays open, which is why (c) is recommended.

## The countersign lines (respond with either)

- `GO D1-V2 (c) spec sha16 <sha16-of-spec>` — I arm the watcher, run acquisition,
  +24 h retest fires automatically, receipt → notarized INDEX → MPR row.
- `HOLD D1-V2` — nothing fires; the spec stays staged; v1 NOT-RETAINED remains the
  record of the day.

**Spec sha16:** `040f272ceb48445a` (verify locally: `sha256sum xcom-dev/xgia/XCOM-D1-INSTRUMENT-V2-OFFLINE-EQUIVALENT.json | cut -c1-16` — I did NOT pre-commit this line; cross-check it when countersigning.)
