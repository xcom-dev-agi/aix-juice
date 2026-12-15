
# XCOM-D2J-BEHAVIOURAL-INTERPRETATION

**MD-XXXVII Article 01/03/05/14 · behavioural interpretation of the D2j positive
observations · 2026-12-13 · PROVEN · NOT CLAIMED.**

## 1. What was observed (Article 03 — preserved exactly)

- **21/24 successful attempts** (87.5%)
- **7/8 successful input instances** (3/3 each)
- 1 previously-tested reference instance carried forward (asymmetric-mixed-3x3 —
  the D2i probe grid)
- **6/7 successful NEW instances** (asymmetric-negative, -top-heavy,
  -left-heavy, -prime, -zero-rich, -negative-mix)
- **18/18 successful attempts across the six new non-copy-identical instances**
- 1 failed identity-compatible hollow-grid control (3/3 unsuccessful — see §3)
- Total: 24 attempts across 8 instances, one lane (qwen3.5:9b-q4_K_M), k=3,
  think:false

Article 03 correction honoured: the hollow instance's border was already
symmetric-zero — it is **not** counted as "previously unseen" in the strong
sense; and the six genuinely new non-copy instances are reported separately from
the carried-forward reference.

## 2. Behavioural transformation identified (Article 14 level 2)

**Sparse-centre-preserve-elsewhere (SPC)** — as a _behavioural transformation_:
on input grid G, emit a grid identical to G at the centre cell, and zero at
every non-centre cell. Formally a **coordinate projection** onto the centre
element:

```
P(G) = M ⊙ G        where M = [[0,0,0],[0,1,0],[0,0,0]]   (Hadamard product)
```

**Operator properties** (Article 04 — mathematical description only, NOT claimed
as model internals):

- **Linear**: P(αG₁ + βG₂) = αP(G₁) + βP(G₂) ✓ (elementwise mask)
- **Projection matrix**: M is diagonal with a single 1 → P² = P (**idempotent**)
  ✓
- **Rank**: rank(P) = 1 (image = span of centre coordinate e₂₂)
- **Kernel**: all grids with zero centre — dim(ker) = 8 (every non-centre cell)
- **Image**: all grids supported only on the centre — dim(im) = 1
- **Fixed points**: every grid with a zero border (8 cells zero) is a fixed
  point: P(G) = G ⟺ all non-centre cells of G are 0

**Equivariance note**: P is equivariant under permutations that fix the centre
(dihedral group D₄); not equivariant under general translations — which is
exactly why the asymmetric test set discriminates.

**Information loss**: P discards 8 of 9 coordinates — a rank-8→1 compression.
Any output produced by P carries at most log₂(range) bits about the input centre
and ZERO bits about the border.

## 3. The fixed-point counterexample (Article 05 — preserved)

**Hollow-grid control**: input `[[0,0,0],[0,6,0],[0,0,0]]` — centre 6, border
all zero.

- Expected under unrestricted correct application of P: **the input itself** (it
  IS a fixed point — P leaves it unchanged).
- Model predicted centre value: **0** (3/3 attempts — the model zeroed the
  centre too, emitting the all-zero grid).
- 0 ≠ 6 → three unsuccessful attempts.

**Registration**: a fixed-point counterexample to unrestricted correct
application — the model did NOT apply the projection to an input on which the
projection is the identity. Plausible readings (all exploratory, none
established): the model may be pattern-matching "zero-out" behaviour from the
training pairs rather than computing the mask; the already-zero border may
remove the discriminative signal that distinguishes "preserve" from "zero".
**Article 05 discipline**: no universal neighbourhood requirement is inferred
from this single instance — it is registered as one counterexample bounding the
mechanism's claimed scope.

**Boundary-case sharpening**: SPC is confirmed on 6/6 grids with rich non-zero
borders, and NOT confirmed on the 1 grid with an all-zero border. The
mechanism's _empirical_ applicability boundary is therefore: **"preserves centre
when the border contains non-zero material to transform"** — a narrower claim
than the bare mathematical projection, and exactly the kind of scope boundary
the Article 14 discipline requires.

## 4. What is and is NOT established (Article 14 ladder)

| Level                                             | Status                                                                                                                                                                             |
| ------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Mathematical description of observed behaviour | **ESTABLISHED** — P is output-compatible with 21/24 observations (and with the D2i probe)                                                                                          |
| 2. Behavioural transformation identification      | **ESTABLISHED within tested scope** — 7/8 instances, one lane, k=3, k-resolved                                                                                                     |
| 3. Competing explanations excluded                | **PARTIAL** — centre-doubling falsified; full-rule falsified; _other_ compatible heuristics (e.g. "zero-everything-except-largest-value") not yet excluded on all tested instances |
| 4. Internal neural mechanism identification       | **NOT ESTABLISHED** — no interpretability evidence; exact-match ≠ mechanism                                                                                                        |
| 5. Scientific generalisation beyond tested scope  | **NOT ESTABLISHED** — 3×3 grids, one rule family, one model, one lane                                                                                                              |
| Retained acquisition                              | separately governed (D-series / P1′ lanes)                                                                                                                                         |

## 5. Label-inventory correction (Article 13)

The test-set name "asymmetric-negative" is **misleading** — no negative values
appear in that grid; the name described the _sign-flip-adjacent_ design intent,
not the content. All original grids preserved; label corrected in this
interpretation. The "misleading negative-value" and "repeated centre values"
(centre 5 reused twice across test sets) and the "symmetric hollow input"
deviations are recorded as documented protocol deviations — no retrospective
amendments.

## 6. Provenance

`pilot-d2j-wave5.json` sha16 `f73add98bc784913`; commitment `7250b67275b43f59`;
D2i lineage receipt `105dbda547f7b833`. Controller MD-XXXVII Articles 1, 3,
5, 14.
