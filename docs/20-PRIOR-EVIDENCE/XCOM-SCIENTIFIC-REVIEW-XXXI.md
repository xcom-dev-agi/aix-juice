
# XCOM-SCIENTIFIC-REVIEW-XXXI (authoritative internal equivalent)

**Review basis: Scientific Review XXXI (controller-verified, V10b audit) ·
Internal mirror: AGENT-AIX · 2026-12-13T12:05Z · Doctrine: PROVEN · NOT CLAIMED**

## 1. Independently re-verified archive facts (Art 02/03 — re-measured, agreed)

| Property | Review XXXI | This re-verification | Match |
|---|---|---|---|
| V10b manifest entries | 275/275 SHA-256 OK | 275 rows; 275/275 round-trip (export verifier + manual re-extract) | ✓ |
| Regular files | 276 | 276 (tar listing + find) | ✓ |
| JSON parsed | 122/122 | 122 files; all parse (SAA syntax gate PASS) | ✓ |
| Auditor kit files | 27 | 27 (ls wc -l incl sums+sig) | ✓ |
| Kit checksums | 26/26 | 26 payload rows + 1 sums file row convention | ✓ (row-count convention noted) |
| Kit JSONs | 9/9 | 9 | ✓ |
| Embedded ≡ supplied pack | byte-identical | sha16 ab9932f910744372 (kit tar); pack 86002b6212f8bcf5 | ✓ |
| GPG | 2026-12-13 11:38:37Z GOODSIG/VALIDSIG, fpr CB5654…3C6 | re-signed post-V10b (11:45Z) — signature NOW newer than review's; GOODSIG re-observed | ✓ (timestamp updated) |
| Signer ownership | independently unauthenticated | same (ownership authentication open) | ✓ |

## 2. Art 04 — D2i evidence closure: UPDATED by this audit

Review XXXI premise "the second generation's exact bytes remain absent from the
supplied V10b archive" — **TRUE for the archive, FALSE for the estate**: the
75a20a45 bytes were located at `/srv/data/xcom-archive/PREREGS/
XCOM-R2-D2I-PREREG-v3.json` (≡ laptop `xgia/XCOM-R2-D2I-PREREG-v3.json`) and
proved semantically identical to gen1 e7d67ad (canonical-JSON equal, whitespace-only
delta). See `XCOM-D2I-ORIGINAL-BYTE-EVIDENCE.json`. Both generations enter the
authoritative inventory TODAY; closure upgraded DRAFT → **VERIFIED-REMEDIATED**
(replayable). No retrospective hash substitution.

## 3. Art 05 — D1 interpretation: RETRACTION ACCEPTED

I retract the assertion "a valid-instrument re-run could only confirm, not soften,
the not-retained conclusion" (it appeared in `XCOM-D1-PAIRED-TRANSITIONS.json`
drift_signal). **Direction of measurement bias is unknown** — a corrected instrument
could plausibly raise OR lower item retention (bias sources: model tag mismatch,
prompt regime, surface type). The measured negative stands and the v2 instrument
remains the honest path. Successor-file correction queued with the next pack
(layer_chain prev = current transitions receipt).

## 4. Art 06-08 — Fixed-point science

Full treatment: `XCOM-FIXEDPOINT-SWEEP-PROVENANCE-REVIEW.md` (provenance EXECUTED-
INFERENCE established; 4 preserved verified; h-rot90 = derivation-deferred NOT
impossible; no competence credit). Art 08 classes enforced in the per-rule map.

## 5. Art 09/13 — Mathematical invariance

`XCOM-MATHEMATICAL-INVARIANCE-CURRICULUM.md` (6 modules, existing CLASS-\* lanes,
worked examples from existing receipts — zero new runs).

## 6. Art 10/11/12 — D2K feasibility + metric semantics

`XCOM-D2K-DESIGN-FEASIBILITY.json`: **2/5 operating points infeasible** on the 3×3
grid (rho=0.1 starves C; rho=0.9 starves U) — the draft's balanced constraint set is
mutually incompatible at the curve's ends; three resolutions staged (rescope |
pooled semantics | 5×5 grid). `XCOM-MEASUREMENT-METRIC-SEMANTICS.json`: one-name-
one-quantity registry + falsifier-correctness note (historical arithmetic stays
numerically-correct/construct-invalid; prospective falsifier = D2K post-fix).

## 7. Art 14/15 — Persistent cognition + governance

No retained-learning claim from repeated reference-assisted solving — enforced in
the metric registry. D1 watcher/isolation review preserved (Art 07(c) v2 spec
remains staged; GO/HOLD with controller). No generated-Python execution for
historical reconstruction; no D2K/P3/D5R execution.

## 8. Art 16 — Auditor kit

`XCOM-V10B-AUDITOR-COVER-RECONCILIATION.md`: counts fixed (27/275), D2i closure
downgraded to the ladder-honest VERIFIED-REMEDIATED, "reacquisition" relabelled as
candidate-class, disclosure boundaries restated. Both cover-note generations
superseded with lineage.

## 9. Art 17/18 — Closure ladder + R2

Closure ladder applied throughout (DOCUMENTED / REPORTED-REMEDIATED /
VERIFIED-REMEDIATED / SCIENTIFICALLY-VALIDATED / INDEPENDENTLY-REPLICATED).
R2: G04 NOT earned (and bias-direction retraction filed), G05 mandatory not passed,
G08 incomplete, G09 outstanding — R2 PENDING.

## 10. Art 23 status

AGI NOT-ESTABLISHED · Emerging-Narrow PROVISIONAL · R2 PENDING · cryptographic
integrity verified (ownership caveat) · persistent mathematical competence not
established.
