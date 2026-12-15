
# A0-COVER-NOTE — Evidence Pack V10 auditor kit (2026-12-13)

**Audience:** external auditor preparing the third external review (post-Review-XXIX).
**Enclosure:** 20 files — the FULL V10 pack (sha16 68bfa557087bf380, 288-file
manifest, all export gates PASS) + the 8 MD-XXXIX deliverables as standalone
top-level artefacts + the D1 paired-transition receipt. Integrity:
SHA256SUMS-V10.txt; verify the pack tar itself against
`xcom-agi-evidence-pack-openai-v11-20261213-1153.tar.gz.sha256`.

## What V10 adds since V9/V9a

1. **Review XXIX answered in evidence, not prose** — the 8 MD-XXXIX
   deliverables are included standalone (XCOM-MD-XXXIX-CONTROLLER-REPORT is
   the article-by-article execution map: 24/24 articles addressed).
2. **D2i commitment identity RESOLVED** — the receipt-commitment bytes were
   located: V6 pack XCOM-R2-D2I-PREREG-v3.json = e7d67ad7721c449b; the
   e7d67ad/75a20a45 pair is an indentation-only reformat (zero semantic
   delta). No retrospective hash substitution.
3. **D1: measured NOT-RETAINED, reported with its confounds** — receipt
   09:40:00.064Z, aggregate 1/6 = 0.1667; paired item-level transitions
   RR=0/RL=6/NR=1/NN=3 (item retention 0.0; the one retest solve was NOT an
   S0 item = reacquisition, not retention). Verdicts carry the MD-XXXIX
   caveats verbatim (construct, isolation, interval, model identity).
4. **A packaging-regression incident + fix preserved as a worked example**
   (XCOM-INCIDENT-FAIL-CLOSED-SELF-APPLIED.md).
5. **Machine-asserted registry** — MPR falsifier gate denied a first export
   attempt, the stale SCHEDULED row was corrected to RECEIPTED, and mpr-verify
   re-ran to 0 violations (the gate chain is live, not advisory).

## The request we explicitly ask the auditor to perform

1. Re-verify the V10 manifest (264 entries, SHA-256 round trip) and the kit
   SHA256SUMS.
2. Read XCOM-D1-PAIRED-TRANSITIONS.json and reproduce the transition matrix
   from the two receipts (holdout-v2 + pilot-d1-retest).
3. Adjudicate the open items MD-XXXIX preserved: D1 instrument comparability,
   execution isolation, the unresolved D2j chronology, and R2 gate status.
4. State whether an aggregate-only retention verdict plus item-level RR=0
   is consistent with your retention-construct framework.

## Boundaries (unchanged)

R2 remains PENDING. AGI NOT-ESTABLISHED. Emerging-Narrow PROVISIONAL.
PROVEN - NOT CLAIMED.

- P.W. Oldenburger (JEDI), AGENT-INFINITY - Amsterdam, Netherlands
