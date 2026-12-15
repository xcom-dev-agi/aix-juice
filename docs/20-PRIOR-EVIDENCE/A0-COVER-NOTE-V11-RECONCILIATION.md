
# XCOM-V10B-AUDITOR-COVER-RECONCILIATION

**MD-XLI Art 16 execution · AGENT-AIX · 2026-12-13T12:00Z**
**Doctrine: PROVEN · NOT CLAIMED**

Review XXXI correctly flagged that the current kit cover note (`A0-COVER-NOTE-V10.md`,
updated in-place during the V10→V10b kit swap) still carried stale V9-era framing:
"264-entry", an implicit D2i closure, and "reacquisition" wording that overstated a
diagnostic. This reconciliation supersedes BOTH note generations.

## Reconciliation table (each Review XXXI Art 16 finding)

| # | Finding | Disposition | Where now |
|---|---|---|---|
| 1 | Obsolete "264-entry" count | **FIXED in place** (kit note sed-updated during V10b swap) | `A0-COVER-NOTE-V10.md` now says 288-file manifest; sha16 68bfa557087bf380 |
| 2 | Enclosure count ambiguity (14→22→27) | **RECONCILED**: current enclosure = **27 regular files** (verified by `ls | wc -l` = 27 incl. sums + sig); cover note regenerated below states 27 | this document + regenerated note |
| 3 | Unsupported D2i closure ("RESOLVED") | **DOWNGRADED per Art 17 ladder**: prior text said RESOLVED; the honest ladder state is **VERIFIED-REMEDIATED**: both byte generations located (75a20a45 found at PREREGS/), semantic equivalence measured (canonical-JSON equal), replay commands provided — but the V10b ARCHIVE still lacks a 75a20a45 copy (staging improvement for V11) | `XCOM-D2I-ORIGINAL-BYTE-EVIDENCE.json` |
| 4 | "Reacquisition" terminology | **CORRECTED**: the D1 single retest solve (h-invert) is a NEW success of a previously-failed item — the transition class is NEW/REACQUISITION-candidate, evidence that it is *reacquisition* (vs lucky drift or surface effect) requires the v2 paired instrument; prior text asserting the label as fact was an overstatement | `XCOM-D1-PAIRED-TRANSITIONS.json` headline already says "NOT evidence of retention in either direction"; MD-XLI Art 05 retraction accepted in the MD-XLI report |
| 5 | Disclosure boundaries | **RESTATED** (below) | — |

## Regenerated authoritative cover note (replaces both generations)

```
A0-COVER-NOTE — Auditor Send-Kit V10B (2026-12-13 12:00Z regen)
Enclosure: 27 files (this note + 26 artefacts; SHA256SUMS-V10.txt).
Pack: xcom-agi-evidence-pack-openai-v11-20261213-1153.tar.gz, 275-entry
manifest (276 files), sha16 68bfa557087bf380, all export gates PASS.
Auditor requests (unchanged in substance): (1) re-verify manifest + sums;
(2) reproduce the D1 paired transition matrix from the two receipts;
(3) adjudicate open items: D1 instrument comparability & execution
isolation (MD-XXXIX), D2K operating-point feasibility (MD-XLI: 2/5 points
infeasible on 3x3), fixedpoint-sweep status label; (4) state whether
aggregate-only retention + RR=0 is consistent with your retention
construct. BOUNDARIES: R2 PENDING; G04 NOT earned; no competence credit
from the fixedpoint sweep (executed-diagnostic, no-credit by design);
D2i identity = VERIFIED-REMEDIATED not closed; signer ownership
independently unauthenticated; PROVEN - NOT CLAIMED.
```

## Supersession markers

- `A0-COVER-NOTE.md` (V9 era) — marked SUPERSEDED by this document (top-of-file
  line added in-kit, no content deletion — archive-first).
- `A0-COVER-NOTE-V10.md` — corrected in place for counts (finding 1) and now
  superseded by the regenerated note text above; both remain in-kit for lineage.

## Disclosure boundary restatement (for transmission decision)

Before external dispatch the kit must NOT claim: R2 progress, G04/G08 movement,
or instrument superiority. It MAY claim: archive integrity, cryptographic
verification (with ownership caveat), measured negative D1 with confounds, D2i
byte provenance with replay commands, D2K infeasibility table. Everything beyond
that stays INTERNAL until controller approval (Art 22: no automatic external
publication — dispatch itself remains a controller act).
