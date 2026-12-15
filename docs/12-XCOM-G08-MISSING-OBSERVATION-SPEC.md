
# XCOM-G08-MISSING-OBSERVATION-SPEC (Review XXXVI Art 13)

## Observation classes (mutually exclusive, every request terminal state exact one)

| Class | Detection | Receipt field | Score treatment |
|---|---|---|---|
| transport-error | HTTP/network failure, non-2xx | `obs=transport_error` | excluded from valid set; counted in denominator report |
| timeout | no response within declared budget | `obs=timeout` | excluded from valid set |
| empty-response | 2xx, zero-length/whitespace payload | `obs=empty` | excluded (fail-closed, lesson e517c04ba92d86f3 — never coerced to conf 0) |
| invalid-output | parse failure after extraction attempts | `obs=invalid` | excluded from valid set |
| missing-confidence | answer present, no confidence token | `obs=no_conf` | answer valid for accuracy; excluded from calibration subset |
| incorrect-answer | parsed answer ≠ oracle (Art-12 taxonomy) | `obs=incorrect` | valid observation: accuracy denominator + confidence-vs-correct calibration |
| correct-answer | parsed answer == oracle | `obs=correct` | valid observation |

## Rules (binding)
1. **No silent exception-to-zero conversion** — any unhandled exception aborts the runner (fail-closed) rather than becoming a score.
2. **Zero valid observations → metrics UNDEFINED** (reported as `"undefined_invalid"`-class, never 0.0).
3. **Complete observation coverage reported per receipt:** counts per class + valid-fraction; a receipt without the coverage block is INVALID.
4. **Calibration metrics** (Brier/ECE-family) computed over correct+incorrect only — calibration metrics over an empty or transport-degraded subset are UNDEFINED.
5. **Historic receipts preserved as-is** (exploratory); successor instrument receipts adopt this taxonomy.
