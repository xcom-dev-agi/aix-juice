
# XCOM-MATHEMATICAL-PROPERTY-CURRICULUM

**MD-XLII Art 11/16 execution · AGENT-AIX · 2026-12-13T14:25Z**
**Lanes: CLASS-MATH + CLASS-LOGIC + CLASS-NN + CLASS-STAT + CLASS-EPI (no new infrastructure).**
**Doctrine: PROVEN · NOT CLAIMED**

Five modules — each with a DEFINITION, a THEOREM-or-COUNTEREXAMPLE pair, and the
measured XCOM example. Every module's counterexample is verified computationally in
`XCOM-FIXEDPOINT-SWEEP-ADJUDICATION-V2.json`.

## Module P1 — Identity functions & fixed-point spaces

**Definition.** Fix(F) = {x : F(x)=x}; for linear F on V, Fix(F) = ker(F−I).

**THE COUNTEREXAMPLE (Art 07/11 — verified).** A function can be an involution
(F∘F = id) with an **empty** fixed-point set: F(x)=9−x on {0,…,9}.
Fixed-point-free involutions on finite sets exist exactly when the set has even
cardinality — here |{0..9}|=10 (even). The 2×4 "no fixed point" reading of the old
sweep is thereby replaced by a proof, not a deferral.
*Fixed-point-free ⇒ no probe of that property can succeed; the correct scientific
output is the N/A with proof.*

**CLASS-MATH row:** `PROP-P1 FIX-SPACES · involution may be fixed-point-free · verified counterexample: h-invert on {0..9}`.

## Module P2 — Involutions

**Definition.** F∘F = id. Over a finite alphabet A: every involution is a product of
disjoint transpositions + fixed points; #Fix(F) ≡ |A| (mod 2).

**Instrument content.** h-invert (9−x: transpositions (0 9),(1 8),(2 7),(3 6),(4 5)
over 10 symbols — zero fixed cells), h-fliplr (row reversal: involutive but
fixed-point-free on row [[a,b]] with a≠b), h-rot180 (involutive, fixed points =
180°-symmetric grids). A probe suite that only asserts "identity held" on
F-involutive rules measures the WRONG property whenever Fix(F)=∅.

**CLASS-MATH row:** `PROP-P2 INVOLUTIONS · Fix-count parity; fixed-point-free class · worked: h-invert transposition structure`.

## Module P3 — Idempotent operators & projections

Recap from MD-XLI M2/M3 with the NEW semantics boundary (Art 15): for the D2i-class
projection probe, a_U's denominator rule is *minimum sample size*, not *definition*:
|selected U| = 1 is DEFINED but fails min-n; |selected U| = 0 is undefined.
**Both distinctions now carry distinct labels** in
`XCOM-MEASUREMENT-METRIC-SEMANTICS-V2.json`.

**CLASS-MATH row:** `PROP-P3 IDEMPOTENCE · defined-vs-min-n split · worked: a_U at |U|=1`.

## Module P4 — Group actions, invariant subspaces, equivariance, composition, linearity

Composition of involutions: (F∘G)⁻¹ = G⁻¹∘F⁻¹; Fix of a composition is generally
**not** the intersection of Fix's (measured example: rot180∘fliplr has different
fixed points than either). Linear action on Z_p^{mn}: the grid-symmetry group D₄
acts; Fix(rot180) = symmetric subspace (dim grows with symmetry class).
Equivariance + Fix: Fix(F) is G-invariant per MD-XLI M4 — unchanged, still the
sample-efficiency engine for probes.

**CLASS-NN row:** `PROP-P4 ACTION+COMPOSITION · Fix(∘) ≠ ∩Fix (verified) · worked: rot180∘fliplr counterexample`.

## Module P5 — Oracle construction & measurement semantics (capstone)

= `XCOM-MATHEMATICAL-ORACLE-VALIDATION.md` six-field contract + the V2 metric
registry corrections (defined≠min-n; undefined-at-zero-attempts; per-cell vs joint
distinct even at full-change; balanced==weighted ⇔ |C|=|U| OR a_C=a_U; new-success
≠ reacquisition). Taught via the four XXXII counterexamples, all computed.

**CLASS-STAT/EPI rows:** `PROP-P5 ORACLE-SEMANTICS · six-field contract + 4 counterexamples`.
