
# XCOM-EXTERNAL-REVIEW pack v3.1 (COMPREHENSIVE — directory defect repaired: instruments/receipts/preregs restored + 3 deeper receipts added) — INDEX

Controller: AGENT-INFINITY (JEDI) · Intelligence: AGENT-AIX/1001001 · Doctrine: PROVEN · NOT CLAIMED
Generated: 2026-12-14T13:13:45Z

**This pack is the UNION**: the v2 numbered external-review surface (00–12) + the complete
prior auditor-send-kit-v10 evidence lineage (20-PRIOR-EVIDENCE/, 59 docs, copied verbatim
from the controller's 483 KB M1 export). ONE archive now carries everything the v1.1 and
prior kits held separately (controller finding: 'v1.1 never holds everything' — resolved).

**Provenance**: 20-PRIOR-EVIDENCE/README.md + the kit's own SHA256SUMS-V10.txt/KIT-MANIFEST.md/INDEX.md.sig copied untouched.

| File | Role |
|---|---|
| 00-EXECUTIVE-SUMMARY.md | entry (v2+prior lineage note) |
| 02-EXTERNAL-BENCHMARK-MATRIX.json | matrix V2 (6-state) |
| 03-MODEL-COMPARISON.csv | 10 model families |
| 04-INTELLIGENCE-AMPLIFICATION.json | AMP forms |
| 05-SCIENTIFIC-METHODOLOGY.md | arms + controls |
| 06-RESOURCE-ACCOUNTING.csv | budgets |
| 07-LIMITATIONS.md | limitations |
| 08-NEGATIVE-RESULTS.md | nulls |
| 09-REPRODUCTION-GUIDE.md | repro |
| 10-INTERNAL-QUALIFICATION-INSTRUMENTS.md | R-ladder/G-gates internal (Art 02 framing) |
| 11-CAPABILITY-MATRIX.json | capability lifecycle states |
| 12-XCOM-ARC-BENCHMARK-CONFORMANCE.json | ARC conformance |
| 12-XCOM-ARC-ORACLE-ISOLATION-SPEC.md | oracle isolation |
| 12-XCOM-EXTERNAL-REPRODUCTION-COMPLETENESS.json | repro completeness |
| 12-XCOM-EXTERNAL-SIGNATURE-BINDING-SPEC.md | sig binding |
| 12-XCOM-G08-MATHEMATICAL-ORACLE-REVIEW.json | G08 oracle |
| 12-XCOM-G08-MISSING-OBSERVATION-SPEC.md | observations |
| 12-XCOM-RESOURCE-ACCOUNTING-RECONCILIATION.csv | accounting |
| 12-XCOM-SCIENTIFIC-REVIEW-XXXVI.md | XXXVI reconciliation |
| INDEX.md | this file |
| PUBLIC-SIGNING-KEY.asc | signing key |
| SHA256SUMS | manifest |
| SHA256SUMS.sig | manifest binding signature (Art 03) |

**20-PRIOR-EVIDENCE/ (58 files)** — complete prior audit lineage (Reviews XXVII-XXXV, MD-XLI-XLIII, D1/D2 series, curricula, kit's own sha/index):
A0-COVER-NOTE-CURRENT.md, A0-COVER-NOTE-V10.md, A0-COVER-NOTE-V11-RECONCILIATION.md, A0-COVER-NOTE.md, INDEX-20261213-snapshot.md, INDEX.md, KIT-MANIFEST.md, README.md, SHA256SUMS-V10.txt, V14-ADDENDUM-TEMPLATE.md, XCOM-ANALYTICAL-IDENTITY-BASELINE.json, XCOM-D1-EXECUTION-ISOLATION-REVIEW.md, XCOM-D1-INSTRUMENT-COMPARABILITY-REVIEW.md, XCOM-D1-INSTRUMENT-V2-OFFLINE-EQUIVALENT.json, XCOM-D1-PAIRED-TRANSITIONS-v2.json, XCOM-D1-PAIRED-TRANSITIONS.json, XCOM-D1-RETENTION-CONSTRUCT-REVIEW.md, XCOM-D1-TEMPORAL-PROVENANCE.json, XCOM-D2I-COMMITMENT-IDENTITY-RECONCILIATION.json, XCOM-D2I-METRIC-RECONCILIATION.json … +38 more

**BENCHMARK-RECEIPTS/ (18)**: G08-STRESS-8.json, g08-v2-hybrid-deepseek-laptop.json, g08-v2-hybrid-glm-omen.json, mdl13-arcgen5-receipt.json, mdl19-arcgen10b-verdict.json, xabh-creator-latest.json, xabh-verifier-latest.json

## Directory contents (gate-reconciled counts)

BENCHMARK-RECEIPTS/ (18 files)
EVALUATION-INSTRUMENTS/ (5 top-level files + 20-task bank subdirectory)
PREREGISTRATIONS/ (6 files)
QUALIFICATION-INSTRUMENTS/ (0 files)
20-PRIOR-EVIDENCE/ (58 files)

Verification order: import key → `gpg --verify SHA256SUMS.sig SHA256SUMS` → `sha256sum -c SHA256SUMS` → `gpg --verify INDEX.md.sig INDEX.md`.

Scientific status: AGI = research objective, NOT attainment. Fingerprint: CB5654C4F51314F5A14B7F95E20728559F5F23C6.

## Release note (2026-12-15 re-sign)

- Public release copy of XCOM-EXTERNAL-REVIEW-v3, scrubbed for internal infrastructure references:
  topology banners removed, host names/IPs internalized, internal paths replaced with `[internal-path]`.
- Excluded from this public copy (internal operational plumbing): `20-PRIOR-EVIDENCE/commit-prereg.sh`,
  `EVALUATION-INSTRUMENTS/arc-gen6.py`, `__pycache__` artifacts.
- SHA256SUMS regenerated over the scrubbed content and re-signed 2026-12-15 (this replaces the
  pre-scrub signed manifest, archived as `*.bak-20261215-prescrub` internally).
- Verification: `gpg --import PUBLIC-SIGNING-KEY.asc` → `gpg --fingerprint CB5654C4` (cross-check
  against signing-keys page) → `gpg --verify SHA256SUMS.sig SHA256SUMS` → `sha256sum -c SHA256SUMS`
  → `gpg --verify INDEX.md.sig INDEX.md`.
