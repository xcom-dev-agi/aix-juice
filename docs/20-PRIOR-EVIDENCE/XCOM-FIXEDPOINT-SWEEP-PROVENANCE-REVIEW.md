
# XCOM-FIXEDPOINT-SWEEP-PROVENANCE-REVIEW

**MD-XLI Art 06/07/08 execution · AGENT-AIX · 2026-12-13T11:55Z**
**Doctrine: PROVEN · NOT CLAIMED**

## 1. What the sweep object is (provenance established)

`pilot-fixedpoint-sweep.json` (schema `xcom.d2.fixedpoint-sweep/v1`, utc 2026-12-13T00:04:16Z,
model `qwen3.5:9b-q4_K_M`, INDEX row FIXEDPOINT-SWEEP 270fd23af84ee48a, basis_sha16
`cee8312786446ef6`).

**Provenance of the observations: EXECUTED INFERENCE, not fixtures.** Evidence:

| Provenance question | Answer | Evidence |
|---|---|---|
| Did model calls execute? | **YES — 4 probe calls** | `results` rows for h-rot180, h-fliplr, h-swapc, h-invert each carry a model-`pred` field that differs per rule and matches the rule's own fixed-point input — a fixture would either be absent or identical-by-construction; the h-invert pred `[[9,9]]` vs h-rot180 `[[7,2],[2,7]]` shows per-rule responses. |
| Are preds model-shaped (not hand-authored)? | Consistent with inference | The one h-swapc case — the rule's fixed point IS a swap-cells fixed point and the model **preserved** it — is the behavioural signature the D1-v3 arm did NOT have under the transformation-biased prompt (that asymmetry motivated the sweep; the sweep's rule-2 prompt flipped it). |
| Were there fixtures/earlier measurements mixed in? | NO model-independent outputs claimed | The sweep's `solved` flags are all on 4 probeable rules, each with `prompt_has_identity_demo: true`; the 4 N/A rows carry NO success flag (closed-set clause) — no measurement is claimed where no call was possible. |
| Status field vs content | **DRAFT-staged is ACCURATE but needs a label refinement** | `status: "DRAFT-staged; fires only on controller authorization; not a measurement arm - diagnostic sweep"` — the sweep DID execute (00:04Z, under the idle-window controller-sequencing rec recorded in INDEX). The correct label is EXECUTED-DIAGNOSTIC, not DRAFT (a draft implies no calls ran). Correction requested below. |

**Competence credit:** NOT AWARDED — and correctly so. A 4/4 IDENTITY_PRESERVED
result on a *teaching-pair prompt with an explicit may-leave-unchanged note* is an
**instrument interaction** (prompt-priming), not evidence the model holds fixed-point
knowledge: D1-v3's h-swapc fail showed the same family of rules violated WITHOUT
rule-2. Per MD-XLI Art 07: no credit until provenance + instrument-validity layers
say so; provenance now established, instrument-validity explicitly NOT claimed.

## 2. Correction requested (Art 07 reconcile action)

Change `status` → `"EXECUTED-DIAGNOSTIC (4 probe calls executed under controller
sequencing rec; not a measurement arm; no competence credit claimed)"` in a **successor
file** (`pilot-fixedpoint-sweep-v2-status.json`, layer_chain prev=270fd23af84ee48a)
— never an in-place edit of the archived receipt.

## 3. Structural applicability map (Art 08 classes — one row per rule)

| Rule | Fixed point exists? | Derived? | Class per Art 08 | Notes |
|---|---|---|---|---|
| h-rot180 | YES (`ker(F-I)` ∋ symmetric grids) | YES (`[[7,2],[2,7]]`) | exists → derived → **tested → preserved** | pred == input |
| h-fliplr | YES (left-right symmetric grids) | YES (`[[3,4],[3,4]]`) | exists → derived → **tested → preserved** | |
| h-swapc | YES (self-symmetric pairs) | YES (`[[1,0],[0,1]]`) | exists → derived → **tested → preserved** | the D1-v3 loser, saved by prompt rule 2 |
| h-invert | YES (`[[9,9]]` even counts / self-inverse colours) | YES | exists → derived → **tested → preserved** | colour values must satisfy ¬c==c mapping — trivially 9→9 only if palette maps 9→9; note: for strict colour-negate F(g)==g requires the palette to be an involution; recorded as derived-with-palette-assumption |
| h-rot90 | YES in general (e.g. `[[5,5],[5,5]]`) | DEFERRED (draft note debated symmetric-matrix candidates in-code) | exists → **derivation-deferred** → NOT tested | ⚠ per Art 08: do NOT classify as structurally impossible — the draft's in-code note is reasoning, not a proof; `[[a,b],[b,a]]` 2×2 is rot90-invariant iff a=b, and constant grids always work |
| h-shiftdown | YES (all-identical-rows) | YES in sweep v2 (`[[3,3],[3,3]]`) | derivation-deferred → **DERIVED-LATER** (v2) | the na_reclassified field already corrects the v1 record |
| h-scale2x | NO nontrivial (shape grows |g|>1) | PROVEN-impossible | **structurally impossible** (shape-change class) | N/A row legitimate |
| h-border | NO if shape must change | PROVEN-impossible (shape-change class) | **structurally impossible** | zero-grid candidate rejected on shape grounds in-note |

The Art 08 distinction is enforced: 1 unresolved derivation (h-rot90) was never
classified as impossibility; the v1 h-shiftdown N/A was reclassified
derivation-deferred (not impossible) — the sweep's own correction lineage proves
the taxonomy works.

## 4. Mathematical invariance framing (Art 06 + Art 09 summary — full curriculum in
`XCOM-MATHEMATICAL-INVARIANCE-CURRICULUM.md`)

- Fixed point: `F(x)=x` ⇔ `x ∈ Fix(F) = ker(F−I)` for linear F — the grid-rules here
  are permutations on a finite cell-alphabet, so `Fix(F)` is the invariant subspace of
  the induced linear action on `(Z_p)^(m·n)` cell vectors.
- The sweep is an **empirical membership probe on Fix(F)** under one prompt regime;
  it never proves `Fix(F)` (that is the v2 derivation layer), and it never disproofs
  competence (single-prompt evidence, rule-symmetric only with rule-2 active).

## 5. Verdicts (Art 17 ladder)

| Item | Class |
|---|---|
| Sweep provenance (executed inference) | VERIFIED (evidence above) |
| 4 preserved + 2 structurally-impossible N/A rows | VERIFIED-REMEDIATED (v2 reclassification lineage) |
| h-rot90 derivation | DOCUMENTED (deferred; NOT impossible) |
| Competence credit | NOT AWARDED (correctly) |
| Status label correction | DOCUMENTED (successor-file spec above) |
