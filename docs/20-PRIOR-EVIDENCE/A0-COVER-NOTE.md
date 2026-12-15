<!-- SUPERSEDED by XCOM-V10B-AUDITOR-COVER-RECONCILIATION.md (MD-XLI Art 16) - kept for lineage -->

# A0-COVER-NOTE — Auditor Send-Kit (2026-12-13)

**Audience:** external auditor preparing the second external audit of the XCOM
AGI & AMP programme. **Enclosure:** 14 files (this note + 13 instrument/evidence
artefacts); see `SHA256SUMS.txt` for integrity.

## What this kit is

The post-V8 evidence pack: the V9 bundle (sha16 `281cec2d6f6c6edc` — V8 plus the
D2i/D2j measurement receipts re-included, manifest 248/248, supersedes V8 for
audit use), the external-review intake record for Review XXVII, the metric
reconciliation and commitment-reconciliation JSONs, the P8 projection-
curriculum module, and the signed INDEX chain (GPG fingerprint
`CB5654C4F51314F5A14B7F95E20728559F5F23C6`).

V9 exists because the controller's own review caught the packaging gap: V8
dropped the two receipts the per-cell recalculation and the fixed-point
counterexample lean on, and the internal review loop caught it before dispatch.
Internal self-correction is part of the evidence, not an embarrassment — treat
the V9-ADDENDUM as a worked example of the correction pipeline operating.

## The request we explicitly ask the auditor to perform

**Run the enforcement invariant yourself.** This pack closes the Review XXVII
finding _«implementations not included in V7… the chronology invariant is not
independently verifiable»_ — the gate code now ships **in-pack**:

- `commit-prereg.sh` — the pre-run commitment gate (writes PREREGS + INDEX row,
  re-signs, emits `commitment_sha16`)
- `xhib_runner_common.py` containing `verify_prereg_committed()` — the launch
  invariant
- `d2i-runner.py` — a runner wired to the invariant
- `post_receipt_chain.sh` + `kit-rotate.sh` — the receipt landing → adjudicate →
  sign → rotate chain

The demo we ask for is deliberate: **attempt to launch `d2i-runner.py` against
an UNCOMMITTED or mirror-missing prereg and watch the invariant refuse it.**
That is the whole point of this kit — the enforcement mechanism is testable, not
merely described. It has refused live twice on the estate (missing mirror; sha16
mismatch) before a third, correctly-committed launch succeeded.

## Verification path (5 minutes)

1. `gpg --verify INDEX.md.sig INDEX.md` → expect **Good**.
2. Compare the INDEX row for the V9 tar against `sha256sum` of the enclosed tar.
3. Locate `verify_prereg_committed()` inside `xhib_runner_common.py` and the
   wiring inside `d2i-runner.py`.
4. Execute the negative demo above (dry, no Ollama lane needed to observe the
   refusal — the invariant fails before any model call).

## Scope note

Every claim in the enclosed reconciliation documents is receipt-backed with a
commitment sha16 lineage; where enforcement was honestly bounded (estate-side
signatures until V8), the commitment-reconciliation document says so in
precisely those words. We make no claim the pack cannot itself verify.

An example of this self-application in action is enclosed as
XCOM-INCIDENT-FAIL-CLOSED-SELF-APPLIED.md — an enforcement mechanism failing
and being repaired inside its own evidence chain.

**XCOM AGI & AMP · AGENT-AIX · 2026-12-13**
