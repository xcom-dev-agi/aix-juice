
# XCOM-PROJECTION-OPERATOR-CURRICULUM

**MD-XXXVII Article 15 · projection mathematics, operator theory, fixed-point
science · 7 modules mapped to existing classrooms (CLASS-MATH / CLASS-LOGIC /
CLASS-NN / CLASS-GEO / CLASS-INFO) · educational only · PROVEN · NOT CLAIMED.**

## Module P1 — Linear operators on grids (CLASS-MATH)

A 3×3 grid is a vector in ℝ⁹ (row-major flattening). A transformation T is
**linear** iff T(αG₁ + βG₂) = αT(G₁) + βT(G₂) for all scalars α,β. The
sparse-centre projection P(G) = M ⊙ G (Hadamard product with the centre mask M)
is linear because it is P(G) = D·vec(G) where D = diag(0,0,0,0,1,0,0,0,0) — a
9×9 diagonal matrix. Every Hadamard-with-constant-mask operator is linear; masks
with non-constant entries are not.

_Worked example_: P([[3,1,7],[2,5,4],[8,6,1]]) = diag picks index 4 →
(0,0,0,0,5,0,0,0,0) → reshape → [[0,0,0],[0,5,0],[0,0,0]] — the exact D2i probe
output.

## Module P2 — Projection operators & idempotence (CLASS-MATH)

An operator P is a **projection** iff P² = P (idempotent). Idempotence means:
applying it twice changes nothing beyond the first application — the output is
already "in place." For a mask-matrix projection, idempotence holds iff the mask
is **binary** (0/1 entries): M ⊙ (M ⊙ G) = (M ⊙ M) ⊙ G = M ⊙ G. A soft mask
(gray values) would NOT be idempotent — it would keep reshaping each pass.
**Testable consequence**: any claimed mask-projection whose repeated application
keeps changing the output is not a projection in this sense.

## Module P3 — Kernel, image, rank (CLASS-MATH)

For the 9×9 diagonal D above:

- **Image** = span{e₅} (the centre coordinate) — dimension **1**
- **Kernel** = every vector with a zero centre — dimension **8**
- **Rank** = 1; **nullity** = 8; rank + nullity = 9 (rank-nullity theorem,
  verified)

_Interpretive discipline (Article 14)_: rank-1 means the operator's output
carries at most one coordinate of information. Any model whose outputs are
exactly P(G) has transmitted **zero information about the border** — which is
why border diversity in the test set cannot influence a P-exact output, and why
border variety in the _prompt_ tests something else entirely (selection of the
transformation, not its execution).

## Module P4 — Fixed points & counterexample science (CLASS-MATH / CLASS-EPI)

A **fixed point** of P is any G with P(G) = G — mathematically, every grid with
a zero border. The hollow-grid observation (input `[[0,0,0],[0,6,0],[0,0,0]]`,
model output centre 0 ≠ 6) is a **counterexample**: the model failed to leave a
fixed point fixed. _Counterexample science_: one instance kills the unrestricted
claim "the model applies P correctly"; it does NOT establish _why_
(pattern-matching? border-salience? training-distribution hole?). The
scope-boundary conclusion is the maximal valid inference. See companion JSON
`XCOM-FIXED-POINT-COUNTEREXAMPLE.json` for the structured record.

## Module P5 — Equivariance (CLASS-GEO / CLASS-NN)

P is **D₄-equivariant**: for any rotation/reflection R that maps the centre to
itself, P(R·G) = R·P(G). Intuition: zeroing the border commutes with any
symmetry that fixes the centre. This explains why symmetric-border test
instances (the wave-2 successes) are _compatible with_ P but do not
_distinguish_ P from rotation-composition heuristics — whereas the
**asymmetric** wave-5 set is precisely the discriminating instrument.
_Educational_: equivariance = "the operator's behaviour commutes with a symmetry
group"; checking it is the standard first test before claiming geometric
understanding.

## Module P6 — Information loss & composition (CLASS-INFO)

P discards a rank-8 subspace: post-projection, no linear query can recover the
border. Composed with any downstream operator, the border is **irrecoverable**
(information-theoretic irreversibility). Quantified: border entropy ≤
8·log₂(range) bits, all destroyed. This is why the D-series ρ-partial-targets
must be judged with `a_C` (changed-cell accuracy) — the unchanged-cell
information is trivially "preserved" by the mask, and claiming credit for it
would be double-counting (Article 09).

## Module P7 — Composition & the mask algebra (CLASS-NN)

Masks compose: M₁ ⊙ (M₂ ⊙ G) = (M₁ ⊙ M₂) ⊙ G. The D-series ρ-curve is exactly a
family of nested masks (growing support), so the family is **totally ordered by
inclusion** — which is why the per-cell metric could be recomputed post-hoc from
any single receipt (the masks are deterministic given (ρ, cell-selection
order)). Composition with NON-mask operators (the full curvature rule, 46 lines)
breaks this linearity — precisely the gap the discriminator probe exposed (both
the 2-op heuristic and the 46-line rule agreed on the probe grid's output, and
the model matched **neither**).

## Completion criteria

Each module: one worked example, one counterexample, one quantitative exercise,
one receipt anchor. Exercises appended to existing classroom pages — no new
registries (Article 15/18).

## Provenance

All worked numbers from `pilot-d2i-rho-curve.json` / `pilot-d2j-wave5.json`
(sha16s `105dbda547f7b833` / `f73add98bc784913`). No new experiments (Article
24).

## Module P8 — Selection-axis design (the confound killer) *(2026-12-13, from the D2i quirk)*

The D2i ρ-curve selected cells **in index order, top-left first** — which silently meant the
*centre* cell only entered the selected set at ρ = 0.7, and the wholesale "cliff" between 0.5
and 0.7 was actually the centre's failure, not a density boundary. The fix is a
**design rule**, not a metric:

> **Never let the selection confound cell identity with cell count.** Stratify the selected
> set by *position relative to the mechanism's claimed locus* (border vs centre vs corner),
> and always include both changed (C) and unchanged (U) cells so that a_C and a_U are both
> defined at every operating point.

Diagnostic power: on set-A's grid, the corrected explorer shows **a_C = 100%** (model
performs the changed cells) but **a_U = 20%** (model destroys unchanged cells) — two valid
metrics pointing at *different behaviours*, and only a balanced selection exposes the
disagreement. c50 estimated from a_C alone (with |U| = 0) was a measurement artifact.

Worked exercise: rebuild the D2i ρ=0.7 selection as {4 border cells that change + 2 border
cells that don't} → a_C = 5/4→1.25 (capped 1.0), a_U = 0/2 = 0% — immediately visible as
"performs the change, destroys the rest," which is the *opposite* of the projection
behaviour the D2j positives suggest. One selection change, full diagnostic separation.
