
# XCOM-D2K-EXECUTABLE-SPECIFICATION-REVIEW

**MD-XLIII Art 14/16/17 execution · AGENT-AIX · measured 2026-12-13T13:18Z UTC**
**Doctrine: PROVEN · NOT CLAIMED**

## 1. Why the supplied draft lags (root cause, measured)

The V12 archive was exported 13:03Z from a freeze tree built on the V10→V12
lineage; the D2K draft file inside it is the **original 3×3 generation**
(verified in-pack: old `a_B (balanced = mean of a_C/a_U weighted by measured
cell counts)`; original falsifier text; NO `amendment_5x5_20261213` block; NO
`selection_semantics`). The **estate draft** has been fully corrected since
(sha16 `37f6cfd31f4997e0`: amendment block + 5×5 executable design + a_B/a_W
rename + corrected falsifier + mask convention + selection semantics).

This is the V8→V9 packaging-regression class again — but for the DRAFT file
rather than receipts: the receipts-gate (remote-listing, v3) covers
`pilot-*.json` + `*.log`, and the D2K draft in the freeze tree was never
re-staged after the estate corrections. **Rule adopted**: every freeze = a
`draft-refresh` copy step for every XCOM-R2-*-PREREG* file the instrument
references, added to the pre-export stage.

## 2. Art 16 propagation status (measured, item by item)

| Correction | Estate draft | In-pack V12 draft | Propagation needed for V13 |
|---|---|---|---|
| 5×5 executable design | APPLIED | MISSING | re-stage draft |
| a_B/a_W names | APPLIED | OLD | re-stage |
| corrected falsifier | APPLIED | OLD | re-stage |
| mask `[x]` convention | APPLIED | MISSING | re-stage |
| `selection_semantics` | APPLIED | MISSING | re-stage |
| **oracle six-field records** (Art 14/17) | PARTIAL — armed probe records exist (`XCOM-FIXEDPOINT-REPROBE-ARMED.json`); the D2K probe-input oracle records are TEMPLATE-SPECIFIED at `XCOM-ORACLE-ENFORCEMENT-CONFORMANCE.json`, actual per-input records land with commit | NOT PRESENT | new per-input records at commit-path |

The estate draft therefore **already carries the approved successors** (Art 16
"propagate into the actual authoritative draft" = DONE on the estate; the
supplied pack is the lagged generation). Original draft generations preserved:
`.bak-20261213-5x5` (3×3) + in-pack copy (historical, committed-by-pack
lineage). No retrospective alteration of any COMMITTED protocol — D2k is not
committed.

## 3. Art 17 — the nine-line full-feasibility reconciliation table

| Reconciliation item | Status | Where |
|---|---|---|
| Full transformation population | MEASURED-DENSITY rule adopted (effective = |actual rule-changed cells|/25, reported alongside nominal) | `selection_semantics` in draft |
| Selected evaluation population | stratified ≥40% per class when class permits, reported separately | `selection_semantics` |
| Effective transformation density | defined above; identity baseline a_W = 1−ρ_eff cross-check | `XCOM-ANALYTICAL-IDENTITY-BASELINE.json` |
| Minimum class sizes | 5×5: per-grid (2,23)(8,17)(12,13)(18,7)(22,3); pooled floor ≥2 | ADJUDICATION-V2 + draft |
| Stratification | ≥40% per stratum, full-vs-selected split explicit | draft `selection_semantics` |
| Pooling | POOLED across grids_per_rho=3, per-grid floor ≥1 | draft `selection_semantics` |
| Rounding | largest-remainder on ρ·25 | draft `selection_semantics` |
| Mask communication | DECIDED: `[x]`-bracket encoding + explicit prose line | draft `prompt_mask_convention` |
| Oracle records | six-field per probe input at commit (BLOCKING, negative-control self-test) | conformance JSON + checklist item 6-7 |

## 4. Art 15 correction incorporated — copy-only claim

Prior draft motivation ("copy-only changed-cell accuracy collapses as
transformation density increases") is REMOVED from the executable spec:
the strict identity predictor's a_C is **0 from the first genuinely changed
cell** (verified: a_B pinned exactly 0.5; a_W = 1−ρ_eff). The corrected
motivation language + the identity-baseline comparison requirement are
referenced from `XCOM-ANALYTICAL-IDENTITY-BASELINE.json`. D2K remains ON HOLD /
UNCOMMITTED.

## 5. Verdict

| Item | Verdict |
|---|---|
| Executable specification (estate) | FULLY RECONCILED, GO-READY pending oracle per-input records at commit-path |
| Supplied (in-pack) spec | STALE by two amendment rounds — re-stage at V13 freeze (draft-refresh rule) |
| Commit | UNCOMMITTED; GO gates: state-machine states 2-4 → commit (controller) |
