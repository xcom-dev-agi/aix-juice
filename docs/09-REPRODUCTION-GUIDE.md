
# XCOM External Reproduction Guide (XEBM Art 09 — V1)

**Audience:** external reviewers reproducing or auditing the measured results.

## 1. What you can reproduce without estate credentials

- **Evidence-pack integrity**: SHA-256 the pack tarball and compare with the published digest
  see SHA256SUMS (this pack); verify the detached signature once the public key is distributed (§4).
- **Receipt arithmetic**: every JSON receipt contains its raw per-item rows; recalibrate metrics
  (root-Brier unbinned, ECE-10bin) from stored rows with any standard implementation.
- **Transition-matrix derivations**: D1 retention values re-derive from per-task solved flags.

## 2. Infrastructure needed for full reproduction

- One GPU host with Ollama ≥0.40; model tags as listed in the model-comparison CSV
  (qwen3.5:9b-q4_K_M, glm-5.3-flash:cloud, deepseek-v4.1-flash:cloud, or your own lanes —
  the runners are lane-agnostic: they take a base URL + model tag).
- **Task banks**: ARC-AGI-1/2 evaluation corpora from arcprize.org (official sources);
  the frozen banks (`g08-cal1-bank-20.json`, pinned-20 manifest) ship inside the evidence pack
  with sha16 anchors.
- **Runners**: the evaluation runners are single-file Python 3 (stdlib only — urllib/json/math);
  copy the runner code from the pack (e.g. `g08-v2-hybrid.py` pattern: per-item rows, edge
  self-tests before generation, fail-closed empty handling, append-only receipt).

## 3. Protocol-critical gotchas (learn the hard way so you don't have to)

1. **Thinking-separated model lanes**: some models stream reasoning via a separate `thinking`
   field leaving `content` empty on terse prompts — parse BOTH fields or you under-score (we
   measured a 0/10 vs 7/10 discrepancy from exactly this).
2. **Structured output + thinking**: `format=json` alone lets thinking consume the entire token
   budget; add `think:false` for structured-confidence protocols.
3. **Answer extraction**: never last-line-only; use labeled-answer detection (an "answer:" prefix
   scan walking upward from the end) — we measured 20–40% vs 75–88% accuracy swings from
   extraction alone.
4. **Empty-transport ≠ zero-confidence**: score transport failures as MISSING, never 0 — a
   swallowed empty response once produced a spurious "perfect calibration" receipt here.
5. **Cross-host transport**: mind which host can reach which loopback/LAN endpoint (our firewalls
   block cross-host LAN 11434; tailnet routes are the correct path).
6. **Sampling-frequency confidence is answer-dependent**: it uses expected answers and is valid
   ONLY as an evaluation-time statistic (correctness propensity). Do not present it as deployable
   model confidence — see our construct-reconciliation note; reviewable, not a footnote.

## 4. Cryptographic integrity + public key

- Packs: SHA-256 manifest (per-file) + detached GPG signature.
- **Public signing key: PUBLIC-SIGNING-KEY.asc (this pack), fingerprint
  CB5654C4F51314F5A14B7F95E20728559F5F23C6. Cross-verify the fingerprint against a
  controller-published channel (xcom.dev) before trusting signatures.
- Until then: the SHA-256 manifest alone is verifiable without trusting any key.

## 5. Privacy note (v1.1)

No secrets, tokens or credentials are present in this pack. Estate network
endpoints (private-tailnet IP/MagicDNS names) present in v1 were scrubbed in
v1.1 — runners take lane endpoints via arguments/environment; reviewers supply
their own model endpoint.

## 6. What third parties may access

Publicly published packs and this guide. Internal event store, triage lanes, and operational
telemetry are NOT part of the scientific evidence surface (egress boundaries preserved).
