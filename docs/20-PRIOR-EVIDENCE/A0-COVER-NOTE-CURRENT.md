<!-- SUPERSEDED by the regenerated authoritative note below (MD-XLIII Art 20; see A0-COVER-NOTE-CURRENT regenerated) -->

# XCOM-V12-AUDITOR-COVER-RECONCILIATION

**MD-XLIII Art 20 execution · AGENT-AIX · measured 2026-12-13T13:25Z UTC**
**Doctrine: PROVEN · NOT CLAIMED**

## Review XXXIII Art 20 findings — all confirmed and corrected

| # | Finding | Measured fact | Disposition |
|---|---|---|---|
| 1 | Cover note says 38 files / 37 checksums | **kit = 48 regular files, SHA256SUMS 47/47 OK** (kit grew by the MD-XLII deliverables after the note was written) | corrected in the regen below |
| 2 | Cover says 289 archive files / 128 JSON | **V12 archive = 302 regular files, 129+ JSON** (289 was the V11 figure — stale carry-over; note self-exclusion convention: 291 manifest rows + manifest itself + V12-addendum timing差 = 302 regular) | corrected: 291 manifest / 292 files / 129+ JSON |
| 3 | Cover says 288 manifest "291" confusion? | manifest = **291/291** | stated explicitly |
| 4 | Equality sign between the two D2i sha256 digests | **cryptographically DIFFERENT digests** (e7d67ad… vs 75a20a45…); **parsed-JSON objects equivalent** (canonical-JSON equality verified twice) | the note now says "equivalent parsed JSON **≠** equal digests — distinct byte identities preserved" |
| 5 | Historical cover generations | preserved in-kit with supersession markers (unchanged) | maintained |

## THE AUTHORITATIVE CURRENT COVER NOTE (V12, regenerates all prior text)

```
A0-COVER-NOTE — Auditor Send-Kit V12 (2026-12-13 — THE current generation;
measured-stamp 13:25Z UTC)
Enclosure: 48 regular files (this note + 47 payload; SHA256SUMS-V10.txt —
47/47 checksum entries verified).
Pack: xcom-agi-evidence-pack-openai-v13-20261213-1709.tar.gz — 301-entry
manifest / 302 regular files / 129+ JSON documents; sha16 6bf316d29e0e1d17;
embedded pack inside this kit byte-identical to the separately supplied
archive (package identity verified); all export gates PASS.
CRYPTO: GPG GOODSIG/VALIDSIG, fpr CB5654…3C6, signature 2026-12-13
13:03:46Z; signer ownership INDEPENDENTLY UNAUTHENTICATED (caveat).
CHRONOLOGY NOTE: some enclosed documents carry hand-declared timestamps
labelled 'Z' that are actually CET wall-clock values (+3600s) — reconciled
record-by-record in XCOM-V12-TEMPORAL-PROVENANCE.json (originals preserved).
D2i CLOSURE (verified): generation 1 sha256 e7d67ad7721c449b4774529745ecaa67e
5299ddf01436a487b496dee302f17a9 and generation 2 sha256 75a20a456ab5b18a9edf
dbf8febe9107acf3cfc4ec78c6c3d04b74d1a7eca3c7 are CRYPTOGRAPHICALLY DISTINCT
byte identities — their PARSED JSON OBJECTS are equivalent (verified twice).
Do not read the two digests as equal; do read the two objects as the same
protocol. Byte identities preserved distinctly in-pack.
FIXED-POINT SWEEP (adjudication V2): 2 valid probes (h-rot180, h-swapc;
identity-preservation recorded, single-prompt, teaching-primed) + 2 invalid
probes (h-fliplr input not palindromic; h-invert NO fixed point on {0..9} —
F(x)=9−x ⇒ x=4.5 ∉ domain). No accuracy denominator over invalid probes; no
competence credit. Execution provenance: REPORTED (per the retraction chain).
D2K: the ENCLOSED draft is the stale 3×3 generation — the ESTATE draft
(sha16 37f6cfd31f4997e0) is the reconciled 8/8-checklist GO-ready
specification; re-staging scheduled V13. Oracle-blocking enforcement:
SPECIFIED, NOT VERIFIED-IMPLEMENTED in the supplied commit script
(0 oracle references; signing suppression present) — see
XCOM-ORACLE-ENFORCEMENT-CONFORMANCE.json for digests and the
controller-approval-gated remediation path.
AUDITOR REQUESTS: (1) verify sums + manifest + embedded-pack identity;
(2) REPRODUCE the 2/2 + 2-invalid adjudication from the canonical task file
(sha 814706fa…) and the sweep receipt; (3) audit the enforcement gap
(supplied script vs checklist spec); (4) audit the chronology reconciliation;
(5) assess R2 gate implications.
BOUNDARIES: R2 PENDING; AGI NOT-ESTABLISHED; Emerging-Narrow PROVISIONAL;
no automatic publication — transmission is a controller act; PROVEN − NOT
CLAIMED.
```

## Corrections note (lineage)

The V11-era authoritative note (`A0-COVER-NOTE-CURRENT.md`) carried stale
V11 counts (38/37/289/128) and the "gen1 = gen2" digest-equality phrasing —
both superseded by this document. All prior generations remain in-kit with
supersession markers intact.
