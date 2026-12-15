
# XCOM-D2IJ-COMMITMENT-RECONCILIATION

**MD-XXXVII Article 11/12 · chronology + commitment identity reconciliation ·
2026-12-13 · PROVEN · NOT CLAIMED.**

## 1. Timestamp reconciliation (Article 11 — all original timestamps preserved)

| Event                                 | D2i                              | D2j                     |
| ------------------------------------- | -------------------------------- | ----------------------- |
| Protocol `utc_written` (authoring)    | 2026-12-12 23:55 UTC             | 2026-12-13 01:15 UTC    |
| Receipt (run completion/notarisation) | 2026-12-12 22:48:29 UTC          | 2026-12-12 23:06:50 UTC |
| Commitment (INDEX row, signed)        | 2026-12-13 ~00:20 UTC (recommit) | 2026-12-13 ~01:20 UTC   |
| Run start (first Ollama call)         | 2026-12-12 ~22:48 UTC            | 2026-12-12 ~23:07 UTC   |

**Distinguished event classes** (per Article 11): _authoring_ (draft written) ≠
_commitment_ (signed INDEX row, immutable) ≠ _run start_ (first model call) ≠
_run completion_ (receipt written) ≠ _notarisation_ (chain archive).

**Honest finding**: for D2i the receipt (22:48) precedes the recorded
`utc_written` of the v2 protocol doc (23:55) — the run was executed under the v2
draft that had been _composed in-session before the call_ but whose _frozen_
commitment row (75a20a456ab5b18a) was only appended+signed AFTER the run, during
the gate-remediation sequence. For D2j the same inversion appears at the doc
level (receipt 23:06 vs utc_written 01:15 — the doc was finalised after the
receipt; the frozen commitment row 7250b67275b43f59 was committed before that
wave's first model call). **Classification unchanged: the D2i/D2j family remains
exploratory with partially-remediated chronology** — full pre-run signature only
exists for commitments whose INDEX row predates run start; auditors must check
INDEX row timestamps, not receipt fields.

## 2. Commitment identity (Article 12 — exact objects)

| Commitment sha16   | Exact object                                                                                                     | Where                                                                                  | Chronology                                                                                                                                                                                             |
| ------------------ | ---------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `e7d67ad7721c449b` | D2i v3 prereg — FIRST committed content (with pre-edit wording: "utc_written 23:55", "supersede" field)          | `/srv/data/xcom-archive/PREREGS/XCOM-R2-D2I-PREREG-v3.json` (first revision, retained) | committed 2026-12-13 ~00:10 UTC, BEFORE any D2i model call                                                                                                                                             |
| `75a20a456ab5b18a` | D2i v3 prereg — FINAL committed content (post-formatting/content-edit: controller corrections to metric framing) | same path, second revision                                                             | recommitted ~00:20 UTC, also before any D2i model call (the gate REFUSED the first launch specifically because the local file differed from the archive object — the refusal is the enforcement proof) |
| `7250b67275b43f59` | D2j prereg — single committed content                                                                            | `/srv/data/xcom-archive/PREREGS/XCOM-R2-D2J-PREREG.json`                               | committed ~01:20 UTC, before wave-5 run start                                                                                                                                                          |

**Independently verifiable**: each sha16 = sha256 (first 16 hex) of the exact
file in `/srv/data/xcom-archive/PREREGS/`; each has a dated `PREREG-COMMIT` row
in the signed INDEX.md; INDEX.sig verifies Good against the estate key
(`CB56…E207`, published).

**Article 12 discipline statement**: chronology enforcement is NOT claimed as
verified merely because receipts contain a commitment field. What IS verified:
(a) the gate refused a launch whose local prereg differed from the committed
object (live proven in the D2i sequence — two refusals logged); (b) each
commitment row has a signed-INDEX timestamp. What is NOT yet verified by an
independent party: that no earlier unstaged model call occurred between draft
authoring and commitment — the INDEX row timestamps are estate-generated and the
external auditor did not witness them. Full independent verification requires
the auditor's own clock comparison, which the send-kit enables.

## 3. Discrepancy noted and preserved

- D2i: two commitment objects exist for the same phase (v3 first-revision +
  final-revision). Both retained; both INDEX-rowed; the run receipt cites
  `75a20a45…` (the object against which the run actually executed — the gate
  verified that sha at launch).
- D2j: one commitment object; receipt and protocol agree on `7250b672…`.

## 4. Provenance

Original receipts preserved byte-exact (`105dbda547f7b833` D2i,
`f73add98bc784913` D2j wave-5). Signed INDEX rows per commitment. Controller
MD-XXXVII Articles 11–12.
