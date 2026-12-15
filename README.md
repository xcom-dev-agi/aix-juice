# AIX Juice — Model-Agnostic Intelligence Augmentation

[![verify-pack](https://github.com/jedi-xcom-dev/gh-aix-juice/actions/workflows/verify-pack.yml/badge.svg)](https://github.com/jedi-xcom-dev/gh-aix-juice/actions/workflows/verify-pack.yml)

AIX Juice is a persistent, model-independent intelligence layer measured against a fixed
baseline ladder (A0–A5). The central question: **can persistent intelligence, memory and
context optimization make an existing foundation model *more effective* while using fewer
tokens?**

- `docs/` — the signed methodology + evidence pack (XCOM-EXTERNAL-REVIEW v3, scrubbed for
  internal infrastructure references; SHA256SUMS re-signed over the public content).
- `experiments/` — the matched-arm ladder runner (lane URL configurable via env var).
- `results/` — machine-readable per-arm result receipts (ARC matched matrix, 2026-12-15).
- `protocols/` — preregistered benchmark protocol + hash-lock receipt
  (LongMemEval protocol sha16 `d1f8449e41c64cf7`).

## Provenance, not claims
Every file in `docs/` verifies as `sha256sum -c SHA256SUMS` (signature: `gpg --verify
SHA256SUMS.sig SHA256SUMS`, fingerprint cross-check at https://xcom.dev/signing-keys.html).
A receipt timestamp establishes *when*, never *whether* — correctness requires independent
replication. Negative results ship in the same index as positive ones.

## Proven · not claimed
Built in Amsterdam. Open to collaboration: info@xcom.dev
