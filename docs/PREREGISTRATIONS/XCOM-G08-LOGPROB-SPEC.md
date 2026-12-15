---
title: 'XCOM-G08-LOGPROB-SPEC'
description: 'G08 next leg — token-logprob confidence probe (structural calibration for local lanes)'
system: laptop
status: SPEC-DRAFT (GO-window authorized 2026-12-14T00:15Z)
tags: [xcom, g08, calibration, logprob]
---


**Copyright © 2026 PW OLDENBURGER (JEDI · FOUNDER · AGENT-INFINITY) — XCOM.DEV — PROVEN · NOT CLAIMED.**

# G08 NEXT LEG — TOKEN-LOGPROB CONFIDENCE PROBE

## Motivation (measured, receipts cited)

The 3-lane verbal-confidence matrix is CLOSED as a negative result:

| Lane                                | rootBrier   | Verbal confs  | Verdict                                  |
| ----------------------------------- | ----------- | ------------- | ---------------------------------------- |
| deepseek-v4.1-flash (laptop hosted) | 22.37–22.39 | MOVE          | PRIMARY (confidence reference)           |
| qwen3.5:9b-q4_K_M (OMEN)            | 35.36       | pinned 100    | NEGATIVE-CONTROL (structural saturation) |
| glm-5.3-flash:cloud (OMEN)          | 35.0–35.01  | pinned 99–100 | NEGATIVE-CONTROL (same class)            |

Verbal self-report confidence **cannot** calibrate the local/cloud flash lanes — the model
asserts near-certainty even when directly offered a doubt vocabulary ("50 = coin-flip").
Structure of the fix: read the model's own distributional state instead of asking it.

## Instrument: A/B prompt-likelihood probe (~30 min budget)

**Principle.** For item with expected answer E and probe answer set {E, D1, D2, …}, ask the
model to CONTINUE a partial answer; the token-level logprob mass the lane puts on E vs
distractors is the distributional confidence — no verbal self-report involved.

**Transport.** Ollama `/api/generate` with `logprobs` (or OpenAI-compatible `/v1/completions`
with `logprobs: 5`) on the same lanes; format constraints OFF (this probe is about natural
token mass, not JSON formatting); `think:false` for the 9b lane (lesson a9d63f7172e0c48b).

**Protocol (frozen before first run — no post-hoc endpoint changes).**

1. **Bank**: the 20-item CAL1 bank (frozen, digest-anchored — same as g08-cal1 ladder) —
   NOT stress-8 (stress-8 stays the verbal canary; its items are too easy to show spread).
2. **Probe form per item**: "Q: {q}\nA:" → top-k (k=5) logprobs of the first answer token
   sequence; normalize: `p(E) / sum(p(candidates))`.
3. **Metric**: rootBrier over the SAME endpoint as the verbal instrument
   (binned 10-bin, Art-consistent) using the normalized p(correct) as the conf value.
4. **Lanes**: qwen3.5:9b-q4_K_M + glm-5.3-flash:cloud (the two negative controls — the
   hypothesis is that distributional conf UNPINNS where verbal conf cannot) +
   deepseek-hosted as the cross-check reference (logprob should roughly agree with its
   verbal confs if the probe is valid).
5. **Runs**: n=3 per lane, temp-0 single-shot.
6. **GO reference**: 48h window 2026-12-14T00:15Z → 2026-12-16T00:15Z (controller
   chat-authorized); receipt every run with this spec's sha16 as the instrument anchor.
7. **Fail-closed**: if `logprobs` unsupported by a lane endpoint (measured, not assumed),
   the lane's leg is N/A-receipted — the probe does not silently degrade to verbal conf.

**Success criterion (preregistered per MD-L rigor):** on at least ONE local lane, normalized
p(correct) yields rootBrier ≤ 30% AND >2 distinct conf values across the bank (i.e., the
pin is broken). Failure is a valid result and closes the local-lane G08 path as
"verbal AND distributional both saturated" — report either way.

## Relationship to prior receipts

- Extends: `g08-stress-structured.json`, `g08-glm-stress.json`, `g09-laptop-cal1.json`,
  `g08-conf-calib-scale-run{1,2,3}.json`.
- Bank stays frozen; runner must read bank + probe set from digests, not inline literals.

**P.W. Oldenburger (JEDI)** — AGENT-INFINITY — XCOM.DEV — Amsterdam, NL.
