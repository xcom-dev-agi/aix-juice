
# XCOM-INDEPENDENT-ORACLE-DERIVATION

**MD-XLIII Art 08/09/10 execution · AGENT-AIX · measured 2026-12-13T13:09Z UTC**
**Doctrine: PROVEN · NOT CLAIMED**

Agreement between two implementations is NOT independent validation. Two
implementations sharing one wrong assumption agree on a wrong target — the
fliplr probe was exactly this class ("symmetric rows" instead of column
reversal, applied twice over). This document specifies the four complementary
assurance methods and the independence requirements, inside existing SIV/SEC
infrastructure.

## 1. The four methods (Review XXXIII Art 08 table, operationalized)

| Method | What it produces | When it is sufficient alone |
|---|---|---|
| **Direct computation** | F(input) for the specific probe | Never alone — one point, one implementation |
| **Symbolic derivation** | Algebraic characterization of Fix/ker/image | For structural proofs (involution parity, ker(F−I)) — YES alone for NA_STRUCTURAL verdicts |
| **Finite-domain enumeration** | Exhaustive check of the property on the declared domain | YES alone when the domain is small and finite ({0..9}: 10 cases) |
| **Counterexample analysis** | A refuting instance for universal claims | Complements the others — required for every "always/never" claim |

**Independence requirement (the new part).** The validator (field 6) must differ
from the generator (field 4) in at least one of: (a) method class (enumeration vs
algebra), (b) definition source (task-file `rule` field vs prose restatement), or
(c) implementation author-path (task-derived code vs probe-side restatement).
Record all three in the six-field record.

## 2. Metamorphic properties + discriminating examples (Art 09/10)

Properties verified computationally this session:

- `R₉₀⁴(X) = X` (finite order 4) — `h-rot90` satisfies
- `R₁₈₀²(X) = X` (involution, finite order 2) — `h-rot180` satisfies
- `F_invert²(X) = X` (involution) — `h-invert` satisfies
- `P²(X) = P(X)` (idempotence) — the projection probe satisfies

**The identity function satisfies ALL four** (Art 10's warning, verified). Hence
property-passing ≠ intended-transformation. The gate therefore requires per-probe
**discriminating pairs**: one input where the intended transformation and identity
DISAGREE (e.g. for fliplr: `[[3,3],[4,4]]` → must stay; paired with the canonical
`[[3,4],[3,4]]` → must flip), plus — when Fix(F)=∅ — the structural N/A proof
replaces any positive case.

## 3. Measured in-session verifications (this session's oracle runs)

| Check | Method | Result |
|---|---|---|
| h-invert Fix(F)=∅ on {0..9} | enumeration (x∈{0..9}: F(x)≠x ∀x) + parity theorem | CONFIRMED (NA_STRUCTURAL) |
| fliplr `[[3,3],[4,4]]` fixed point | direct computation + enumeration of palindromic rows | CONFIRMED (ORACLE_VERIFIED) |
| identity baseline a_B=0.5, a_W=1−ρ_eff | direct computation at 5 rho points + algebraic identity | CONFIRMED exactly |
| per-cell vs joint equality condition | enumeration of 4×4 attempt patterns (56.25%/25% example; equality at all-or-nothing attempts) | CONFIRMED — equality at any grid size when every attempt is all-right or all-wrong |

## 4. Classroom rows (Art 21; existing lanes)

- `CLASS-MATH`: `ORACLE-IND-1 four-method ladder + independence triple (a/b/c)`
- `CLASS-LOGIC`: `ORACLE-IND-2 agreement≠correctness (double-same-assumption counterexample: fliplr rows-vs-columns)`
- `CLASS-STAT`: `ORACLE-IND-3 per-cell vs joint: distinct functions, coincident values possible at any grid size (equality ⇔ all-attempts-all-or-nothing)`
- `CLASS-EPI`: `ORACLE-IND-4 metamorphic ≠ identification (identity satisfies all four metamorphic equations)`

## 5. Boundary

No new persistent service or architectural layer; the methods are adjudicator-slot
checks + prereg-committer validation inside existing hooks (per the conformance
review, wiring is controller-approval-gated — MD-XLIII Art 05/26).
