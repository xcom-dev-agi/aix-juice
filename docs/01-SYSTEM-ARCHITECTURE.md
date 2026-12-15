
# XCOM System Architecture (external review view)

**Shape:** agent-native, multi-model research platform on a three-host private
tailnet (m1 controller · omen AI+data · laptop workspace), unified by a single
agent (1001001 / AGENT-AIX) with an auditable receipt-and-changelog discipline.

| Layer | Function | External-visible artefacts |
|---|---|---|
| Model lanes | local Ollama inference (qwen3.5 9b/4b, glm-5.3, deepseek-v4.1) | per-run receipts with model identity |
| Cognitive scaffolding | prompt-protocol layers (answer contracts, constraint statements, extraction) | protocol-family runners (09) |
| Persistent knowledge | validated corpus + entity graph (agent-internal) | described, not exported (per-claim only) |
| Coordination | bounded multi-agent roles over an audited event bus | described; no unbounded autonomy |
| Evidence plane | preregistrations → frozen banks → receipts → signed packs | BENCHMARK-RECEIPTS/, PREREGISTRATIONS/ |

**Ablation mapping (detailed in 04/05):** Arm A = raw lane; B = scaffolding;
C = +persistent knowledge; D = +coordination; E = integrated configuration.
Model competence and architectural contribution are separated by matched,
frozen-bank comparisons only.
