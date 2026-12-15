
# XCOM-MATHEMATICAL-ORACLE-VALIDATION

**MD-XLII Art 12 execution · AGENT-AIX · 2026-12-13T14:20Z**
**Doctrine: PROVEN · NOT CLAIMED**

Oracle-validation specification for EVERY mathematical probe in the D-series and
fixed-point families. Hosted inside existing SIV/SEC infrastructure — **no new
persistent service, registry, or architectural layer** (Art 12 constraint). The
oracle gate is a REQUIRED PRE-CALL stage of `post_receipt_chain.sh`-class runners
and the `[holdout-tasks]`-style integrity gates; it can be enforced inside existing
adjudicator hooks (d1-stubguard / post_receipt_chain adjudicator slot), not beside them.

## The six-field probe contract (ALL fields mandatory before any model call)

| #   | Field                                   | Definition                                                                                                                                   | Failure mode it prevents                                                                      |
| --- | --------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| 1   | **Domain**                              | The exact input set, with the value alphabet spelled out (e.g. cells ∈ {0..9}, grid shape m×n)                                               | h-invert: "fixed point at 4.5" impossible on {0..9} wasn't caught because domain was implicit |
| 2   | **Codomain**                            | The output set + shape mapping (shape-preserving? size-growing?)                                                                             | h-border/h-scale2x class errors                                                               |
| 3   | **Transformation definition**           | F written as executable-from-tasks canonical semantics, NOT prose paraphrase (source: task file `rule` field)                                | The fliplr probe built from a mistaken "symmetric rows" reading                               |
| 4   | **Expected output**                     | F(input) computed BY CODE from (1)-(3), never hand-authored                                                                                  | The h-invert probe asserted [[9,9]] with no F(9)=0 computation                                |
| 5   | **Property applicability**              | WHICH property is being probed (fixed-point / preservation / equivariance) + a proof-or-N/A that the input satisfies it on the stated domain | 2/4 sweep probes carried no applicability check                                               |
| 6   | **Independent mathematical validation** | A second derivation (symbolic or brute-force-enumeration on the finite domain) agreeing with (4)                                             | Catches both construction and definition errors                                               |

## Gate verdicts (ladder per Art 17)

- `ORACLE_VERIFIED` — all six fields present + (4)≡(6)
- `ORACLE_NA_STRUCTURAL` — property provably inapplicable on the domain (e.g. fixed point of F(x)=9−x on {0..9}); record as the N/A WITH the impossibility proof
- `ORACLE_INVALID_PROBE` — input fails the property it claims to probe (h-fliplr [[3,4],[3,4]]); NEVER counted as a model observation
- `ORACLE_UNVERIFIED` — fields missing; stage blocks the call

## Worked examples (from this directive's own counterexamples)

1. **h-invert** (Art 07): Domain {0..9}²-grids; F(x)=9−x. Property: fixed-point.
   Brute-force: for x in 0..9: F(x)==x ⟺ 9−x==x ⟺ x=4.5 ∉ domain ⇒
   `ORACLE_NA_STRUCTURAL` with proof "an involution on a finite set may be
   fixed-point-free" (the formal counterexample Art 11 mandates).
2. **h-fliplr** (Art 08): candidate [[3,4],[3,4]]: F ⇒ [[4,3],[4,3]] ≠ input ⇒
   `ORACLE_INVALID_PROBE`; enumerated valid 2×2 examples: rows palindromic ⇔
   row==row⁻¹: [[3,3],[4,4]] ✓.
3. **h-rot180/h-swapc**: candidates pass brute-force ⇔ `ORACLE_VERIFIED` (the only
   two admissible rows of the original sweep).

## Enforcement wiring (no new layers)

- Adjudicator slot in `post_receipt_chain.sh` gains an oracle-verdict field;
  probe receipts without `ORACLE_VERIFIED|ORACLE_NA_STRUCTURAL` are STUB-REJECTED
  (exit 4, existing fail-closed path).
- `post-receipt` probes cite the task file sha (814706fa…) so definitions are
  canonical-bound, per the canonical-identity closure chain.


## Enforcement upgrade (2026-12-13, controller rec — BLOCKING at commit-prereg)

The oracle gate is wired at **two** points, not one:

1. **Adjudicator slot** (receipt-time, existing): probe receipts carry the
   oracle-verdict field; INVALID_PROBE/UNVERIFIED receipts are STUB-REJECTED
   (exit 4, fail-closed).
2. **commit-prereg checklist (BLOCKING — protocol-time, NEW)**: preregistered
   instruments must list every probe input with its six-field oracle record;
   commit-prereg REFUSES any prereg containing oracle-unverified probe inputs
   (gate-order precedent: refusals before ALL side effects).

**Standing negative-control:** the h-invert fixed-point row (Fix(F)=∅ proven on
the {0..9} alphabet — see ADJUDICATION-V2) is baked into the gate as
`ORACLE_NA_STRUCTURAL` test-object. The gate MUST refuse any prereg claiming
an h-invert fixed-point observation; if it does not, THE GATE IS BROKEN.

**Amendment-rule (pre-commit checklist sentence, MD-XLII controller rec):**
future staged amendments PATCH THE EXECUTABLE FIELD directly and keep the
metadata block as lineage-only — a claim in metadata while the executable
field says otherwise is the A14-class defect and is refused at commit.
