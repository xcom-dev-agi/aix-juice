# AIX Juice — Model-Agnostic Intelligence Augmentation

[![verify-pack](https://github.com/jedi-xcom-dev/gh-aix-juice/actions/workflows/verify-pack.yml/badge.svg)](https://github.com/jedi-xcom-dev/gh-aix-juice/actions/workflows/verify-pack.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25227796.svg)](https://doi.org/10.5281/zenodo.25227796)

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

## News

- **2026-12-15** — Initial public release: signed evidence pack, matched-arm experiment
  results, and a preregistered (sha16-locked) LongMemEval protocol. Verification CI runs on
  every push.
- **2026-12-15** — Evidence receipt standard deposited on Zenodo (draft: DOI
  10.5281/zenodo.25227796, publication pending).

## Provenance, not claims
Every file in `docs/` verifies as `sha256sum -c SHA256SUMS` (signature: `gpg --verify
SHA256SUMS.sig SHA256SUMS`, fingerprint cross-check at https://xcom.dev/signing-keys.html).
A receipt timestamp establishes *when*, never *whether* — correctness requires independent
replication. Negative results ship in the same index as positive ones.

## Proven · not claimed
Built in Amsterdam. Open to collaboration: info@xcom.dev
## Related work

We benchmark **against** — and cite — the upstream instruments our protocols build on, not
instead of them:

- [LongMemEval](https://github.com/xiaowu0162/LongMemEval) (Wu et al., ICLR 2025) — long-term
  memory instrument used by our preregistered protocol; all protocol credit belongs upstream.
- [MTEB](https://github.com/embeddings-benchmark/mteb) & [BEIR](https://github.com/beir-cellar/beir)
  — retrieval/multi-task evaluation methodology references.
- [Zenodo](https://zenodo.org/communities/xcom) — our evidence receipt standard (DOI 10.5281/zenodo.25227796).

<!-- leaderboard:start -->
## Results matrix (auto-generated)

| Arm | n | Result | Model |
|---|---|---|---|
| B | 6 | 4/6 | glm-5.3-flash:cloud |
| C | 6 | 4/6 | glm-5.3-flash:cloud |
| D | 6 | 4/6 | glm-5.3-flash:cloud |

*Generated from results/*.json receipts; every cell traces to a committed JSON receipt under results/.*
<!-- leaderboard:end -->