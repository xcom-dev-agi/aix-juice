
# XCOM Negative Results (published with equal weight — Art 08)

1. **ARC-AGI-2 protocol-engineering family: complete null.** Official evaluation
   split 20-task pinned bank, glm-5.3-flash:cloud: v4 body-only 0/20 · v6
   constraint-propagation 0/20 · v7 hybrid 0/20 · v8 in-call 0/20 · v9/v10
   streaming re-asks 0/20 + 0 near. Best single candidate: 98.9% similarity
   (v7) — the estate record — with 88% and 80.8% runners-up. All three
   near-solves share the same signature: correct digit multisets, wrong cell
   positions (semantic cell-assignment, not geometric error — measured, MDL13).
   Family conclusion: protocol engineering reached its measured ceiling; the
   residual gap is model capability.
2. **Geometric post-hoc converter: 0 conversions.** v5 targeted re-asks
   converted 0/20 — honest null (root cause above).
3. **Verbalised confidence saturation.** 99–100 verbal confidence on GLM and
   qwen9b lanes regardless of correctness; deepseek moves. Treated as
   answer-dependent empirical correctness propensity, evaluation-time only.
4. **Token-logprob transport N/A.** Ollama 0.40.14 silently drops the logprobs
   field on all estate endpoints; capability watch in place. An
   answer-independent confidence instrument remains SPEC-only pending transport
   (09/PREREGISTRATIONS).
5. **0.83-stability pair REFUTED by measurement.** Run-2 re-scoring exposed a
   denominator defect; true values across runs 2–5: 0.667/0.333/0.5/0.5
   (mean 0.444, sd 9.6pp). Printed-vs-receipted arithmetic reconciled.
6. **Zero-correctness "calibration" receipts exposed as transport artifacts.**
   Empty-request swallowing produced a spurious perfect-calibration receipt
   (000 responses from a blocked cross-host route); corrected transport and
   re-run. Fail-closed empty handling adopted estate-wide.
