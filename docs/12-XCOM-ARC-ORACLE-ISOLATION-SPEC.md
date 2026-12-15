
# XCOM-ARC-ORACLE-ISOLATION-SPEC (Review XXXVI Art 04-10)

## §1 Verified leakage (measured, arc-gen6.py)
- `budget_for(te)` sets the generation token budget FROM THE EXPECTED OUTPUT (`te["output"]` cell count) — oracle-derived resource budget.
- The v6 prompt embeds the expected row count: "For EACH of the {er} output rows…" — oracle dimension in-prompt.
- Classification: **v6 = oracle-assisted exploratory evaluation**. Its 0/20 result is preserved as a null, but carries NO benchmark-conformance claim (the protocol made the task easier-and-still-failed; conformance requires the leak removed).

## §2 Isolation contract (binding for any future conformance run)
1. **Solver sees:** permitted train demonstrations (in+out) + test input only. It must NOT see test output dimensions, colours/cell domains, grid size, or any expected-output-derived number.
2. **Prompt budgeting:** token budget derives from train-pair statistics (max train output size × safety factor) or a fixed budget — never from the expected test output.
3. **Solver emission contract:** request format declared in-prompt (rows count the MODEL chooses; pipe-delimited fixed-width stated as format, not as answer structure); frozen predictions written to disk before any evaluator access.
4. **Evaluator (separate process/file):** reads expected outputs, performs §3 validation, computes scores, writes the receipt. Evaluator code never imports from solver code except the frozen prediction file.
5. **Prediction freeze:** `predictions.jsonl` written and sha-anchored BEFORE evaluator run; receipt references both digests.

## §3 Structural grid scoring (Art 07)
A prediction counts as structurally valid BEFORE equality: rectangular (uniform row length), row/column counts present, cell domains checked only when cell-domain info is legitimately available (from train pairs). Exact equality on the 2-D structure. Flattened-string equality is FORBIDDEN as a substitute; it may be reported as an auxiliary similarity metric only (labelled: not a hit).

## §4 Task completeness (Art 06)
Every required test input evaluated; per-task and per-test-input denominators recorded separately in the receipt; official scoring protocol for the applicable benchmark version cited (e.g., ARC-AGI-2 official evaluation protocol) before any conformance claim.

## §5 Causal-interpretation boundary (Art 09)
Family nulls (0/20 across v4–v10) remain preserved as measured results. The previous family conclusion ("residual gap is model capability, not protocol shape") is RETRACTED to: **"the tested protocol family did not produce exact hits; the residual gap is NOT causally isolated between model competence, extraction defects, representation limitations, and oracle-coupled protocol effects."** Future attribution requires an isolation-conformant instrument (§2) run on the pinned bank.

## §6 Model interpretation for the verified leakage
The v6 oracle-assistance made the task EASIER for the solver; the 0/20 under assistance is a stronger (conservative) null than a clean 0/20 — but only the clean instrument can carry any claim at all. No near-solve reconciliation changes: 98.9/88/80.8% were grid-similarity values on 2-D candidate grids (preserved as auxiliary metrics, Art 10).
