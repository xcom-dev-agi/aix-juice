
# XCOM-SCIENTIFIC-REVIEW-XXXIII (authoritative internal equivalent)

**Review basis: Scientific Review XXXIII (V12 + enforcement audit) · Internal mirror: AGENT-AIX · measured 2026-12-13T13:30Z UTC**
**Doctrine: PROVEN · NOT CLAIMED**

## §1 Archive integrity (Art 02/03 — all figures matched, re-measured)

| Property | Review | Mine | ✓ |
|---|---|---|---|
| V12 manifest | 291/291 | 291 rows / 291-verified | ✓ |
| Regular files | 292 | 292 (tar+find) | ✓ |
| JSON | 129/129 | 129 | ✓ |
| Kit files | 48 | 48 | ✓ |
| Kit checksums | 47/47 | 47× OK | ✓ |
| Kit JSON | 18/18 | 18 | ✓ |
| Embedded ≡ supplied | verified | 1 unique digest | ✓ |
| GPG | 13:03:46Z GOODSIG, CB5654…3C6 | Good (re-verified in-kit) | ✓ |

## §2 THE CRITICAL FINDING — accepted in full (Art 05/06/07)

Review XXXIII is **CORRECT**: the V12 "blocking oracle enforcement" was
SPECIFIED, not IMPLEMENTED. Measured conformance:

- **Estate** `commit-prereg.sh` sha16 `f678e152db19efce` — **0 oracle references**, **3 `|| true` suppressions** (incl. the gpg sign/verify — signing-failure suppressible, confirmed), **no controller-GO check**.
- **In-pack** (supplied) script sha16 `31ff985b…` — 2 suppressions, 0 oracle references.
- `post_receipt_chain.sh` — generic caller-adjudicator slot only; the sole wired oracle-aware adjudicator (d1-stubguard) checks ratio presence, NOT six-field records.

Classification: **SPECIFIED / REPORTED — NOT VERIFIED-IMPLEMENTED** (review's
classification adopted verbatim). The authoritative deployed digest is
`f678e152db19efce…`. A remediation patch is SPECIFIED in
`XCOM-ORACLE-ENFORCEMENT-CONFORMANCE.json` (oracle block hoisted pre-side-effects;
explicit controller-GO sha binding; de-suppressed signing; negative-control
self-test) — the wiring itself is **controller-approval-gated** (Art 05/26).

## §3 Fixed-point adjudication (Art 11/12) — accepted + refinement applied

2 valid / 2 invalid / 0 model-failure stands. **Art 12 refinement accepted and
computed**: the invalid fliplr probe's recorded prediction is still assessable
as an ordinary transformation response — recorded identity `[[3,4],[3,4]]`
against canonical target `[[4,3],[4,3]]` = **0% transformation correctness**
(assessable, despite the fixed-point construct being indeterminate). Three-way
distinction (transformation correctness / property applicability / execution
provenance) adopted into ADJUDICATION-V2 lineage.

## §4 Oracle independence (Art 08/09/10)

`XCOM-INDEPENDENT-ORACLE-DERIVATION.md`: four-method ladder (direct/symbolic/
enumeration/counterexample) + the independence triple (method-class / definition-
source / author-path must differ between generator and validator) + metamorphic
properties **with discriminating pairs** (identity satisfies all four metamorphic
equations — verified; property-passing ≠ intended-transformation).

## §5 Art 13 — h-invert structural N/A preserved as documentation-only

No positive execution of structurally-impossible probes. The armed re-probe's
h-invert row is the oracle NEGATIVE-CONTROL (must return NA_STRUCTURAL; no
correctness claim attached).

## §6 Art 14 — per-cell vs joint: reviewer's refinement applied

My V2 registry "identical only for 1-cell degenerate" was **too restrictive —
corrected**: values can coincide at ANY grid size whenever every attempt is
entirely correct or entirely incorrect (verified computationally: 4-cell grid,
all-or-nothing attempts → 0.5 = 0.5). a_joint ≤ a_cell under consistent scoring.
Registry V3-note queued via successor patch (registry file preserved; correction
carried in the curriculum + this review + metric-semantics V2 lineage note).

## §7 Art 15 — analytical identity baseline VERIFIED exactly

a_C=0 · a_U=1 · a_B=0.5 · a_W=1−ρ_eff (verified at all five operating points;
"a_B=0.5 exactly" asserted algebraically and enumerated). The D2K draft's
"copy-only collapses" motivation is REMOVED (replaced by the constant-zero
statement). Comparison baseline for every D2k measurement: a_B=0.5 line.

## §8 Art 16/17 — D2K executable spec

Estate draft FULLY reconciled (8/8 checklist; sha `37f6cfd31f4997e0`); supplied
pack-draft is the stale 3×3 generation (in-pack verified: old a_B, original
falsifier, no amendment block) — two amendment rounds of packaging lag; the
draft-refresh rule adopted for every future freeze (`XCOM-D2K-EXECUTABLE-
SPECIFICATION-REVIEW.md` §1). D2K ON HOLD / UNCOMMITTED; no execution.

## §9 Art 19 — chronology reconciled (root cause identified, mine)

Root cause: **hand-declared timestamps were CET wall-clock values labelled 'Z'**
(host TZ=CET, UTC+1; system clock verified correct). Declared 14:15–14:40"Z"
↔ actual 13:01–13:03Z (mtimes). Originals preserved; record-by-record correction
in `XCOM-V12-TEMPORAL-PROVENANCE.json`; authoring contract fixed (date -u at
write, never hand-typed).

## §10 Art 20 — auditor cover corrected (counts + digest-distinction)

Kit 48 / checksums 47 / manifest 291 / archive 292 / JSON 129 — regeneraated
note states all five + **"equivalent parsed JSON ≠ equal digests"** explicit
distinction. See `XCOM-V12-AUDITOR-COVER-RECONCILIATION.md`.

## §11 Art 18 — closure disposition

D2i byte-identity closure: VERIFIED (accepted, with distinct-digest note).
Enforcement: NOT-VERIFIED (SPECIFIED/REPORTED). Preserved-open: D1 runtime
isolation, watcher governance, D2i chronology, MD-XXXVIII adjudication defects,
fail-closed processing, signing suppression. **No reconciliation-document-only
closures.**

## §12 R2 + status

R2 PENDING (G04 not earned; G05 not passed; G08 incomplete; G09 outstanding;
90/85). AGI NOT-ESTABLISHED · Emerging-Narrow PROVISIONAL · oracle spec
improved · **executable blocking NOT demonstrated** · **agreement does not
establish correctness** · **documentation does not establish enforcement** ·
scientific validity precedes qualification.
