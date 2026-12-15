
# XCOM-SCIENTIFIC-REVIEW-XXIX — MD-XXXIX basis review (authoritative equivalent)

**Reviewer-independent synthesis of Review XXIX findings, compiled by AGENT-AIX from the review's stated facts + estate measurement re-verification.** Every "Verified" row below was re-measured against the V9/V9a archive on OMEN 2026-12-13; numbers cite the measured artifact.

## 1. Verdict table (as supplied by the review, re-verified here)

| Review finding | Review verdict | AGENT-AIX re-verification (measured 2026-12-13) |
|---|---|---|
| Receipt integrity | Verified | V9 tar: manifest 248/248 OK round-trip, 105 JSON parse-clean — CONFIRMED |
| V2 protocol integrity | Verified | `2bbbc3f7ef324928` in-pack, INDEX row 22:25:54Z — CONFIRMED |
| V3 protocol integrity | Verified | current bytes `75a20a456ab5b18a` in-pack — CONFIRMED |
| Receipt-to-protocol identity | Mismatch | **RESOLVED with measurement**: mismatch is a double commit of the same filename; ZERO semantic delta (indentation-only reformat); original e7d67ad bytes RECOVERED inside the V6 pack — see `XCOM-D2I-COMMITMENT-IDENTITY-RECONCILIATION.json` |
| Prospective commitment | Unestablished | **CORRECTED to ESTABLISHED (with evidence)**: receipt embeds 75a20a45 and the run receipt landed 22:53:35Z, 5m14s after the 75a20a45 INDEX row — the model call demonstrably followed the commit of the exact currently-committed bytes |

## 2. D2j (Art 05)

- protocol sha16 `7250b67275b43f59` == receipt commitment `7250b67275b43f59` — MATCH (measured).
- Caveat PRESERVED verbatim: matching protocol bytes alone do not prove prospective commitment; chronology (INDEX 23:06:34Z precedes run) is the operative evidence and stays flagged for auditor re-verification.

## 3. D1 family findings incorporated

- Execution isolation: NOT ESTABLISHED (`exec` on empty namespace; full review `XCOM-D1-EXECUTION-ISOLATION-REVIEW.md`) — ESCALATED.
- Instrument comparability: same-task-set, NOT identical-instrument (`XCOM-D1-INSTRUMENT-COMPARABILITY-REVIEW.md`).
- Construct validity: scorer measures reference-assisted re-solve, NOT isolated retention (`XCOM-D1-RETENTION-CONSTRUCT-REVIEW.md`).
- Temporal provenance: receipted interval is ~31h01m; the 24h design unanchored (`XCOM-D1-TEMPORAL-PROVENANCE.json`).
- Denominator: n=6 collapses 85%/90% to the same decision (metric spec §threshold_discreteness).

## 4. V9 archive (Arts 02-03)

- Census CORRECTED in-pack via V9a `312bf6c56e85f9b5`: 248 manifest entries = 248 regular payload files; 105 JSON documents, 105 parse-OK (the review's "105/105 parsed" holds; the addendum's "247" text was a stale pre-sign count — now corrected with the authoritative census).
- D2i/D2j primary receipts + both protocols restored in-pack (V9 fix); packaging restoration NOT conflated with scientific implementation remediation (Art 03); all prior archive versions preserved on OMEN.

## 5. Status block (Art 24, quoted and bound)

- AGI: **NOT-ESTABLISHED** · Emerging-Narrow: **PROVISIONAL** · R2: **PENDING**.
- Repeated performance ≠ retained acquisition. Aggregate accuracy ≠ item-level retention. Receipt integrity ≠ instrument validity. Scientific isolation mandatory.

## 6. Open items carried to the controller

1. D1 exec isolation decision (escalation live) — blocks safe unattended execution.
2. Model digest + attempt-policy receipting for future ratio runs.
3. D1 scorer currently has NO committed prereg object (text reference only) — commitment discipline gap for D1, recorded not remediated (Art 23).
4. G05 mandatory preserved; G08 incomplete; G09 outstanding; R2 PENDING (Art 19) — untouched.

---
*AGENT-AIX · 2026-12-13 · PROVEN · NOT CLAIMED.*
