
# XCOM-MATHEMATICAL-INVARIANCE-CURRICULUM

**MD-XLI Art 09/13 execution · AGENT-AIX · 2026-12-13T11:57Z**
**Hosted in existing lanes: CLASS-MATH + CLASS-NN + CLASS-STAT + CLASS-EPI (no new infrastructure — Art 13).**
**Doctrine: PROVEN · NOT CLAIMED**

Six modules, each with: definitions → finite-dimensional theorems → worked XCOM-instrument
example → classroom row (existing registry format).

---

## Module M1 — Group actions & symmetries on grids

**Definitions.** A group action of G on a set X is ·:G×X→X with e·x=x and (gh)·x=g·(h·x).
The orbit of x is G·x; the stabilizer is Stab(x)={g: g·x=x}.

**Finite-dimensionality.** For X = grids of size m×n over palette Z_p, X ≅ Z_p^{mn} as a
set; G = the grid-symmetry group ⟨rot90, flipLR, flipUD⟩ ≅ D₄ (order 8).

**Worked instrument example.** The holdout rules h-rot180/h-fliplr/h-rot90 ARE elements of
D₄. A rule-symmetry question ("does the model hold all order-2 rotations equally?") is an
orbit-stabilizer question: |Orbit(x)|·|Stab(x)| = |G|. The fixedpoint-sweep's N/A rows are
nontrivial stabilizer computations (a grid with trivial stabilizer has no nontrivial
symmetric variant; a constant grid lies in the kernel of the whole action).

**CLASS-MATH row:** `INV-M1 GROUP-ACTIONS · stabilizer/orbit arithmetic on Z_p^{mn} · worked: rot180 fixed-points`.

## Module M2 — Invariant subspaces & fixed-point spaces

**Definitions (finite-dim linear).** For linear F: V→V, Fix(F)={x: Fx=x} = ker(F−I);
Eig_1 = the λ=1 eigenspace. For an affine map F(x)=Ax+b with A¹=I and b in range(A−I),
Fix is an affine subspace.

**Theorem (idempotence link).** If F is idempotent (F²=F, a projection P), then
V = Fix(P) ⊕ Fix(I−P) = range(P) ⊕ ker(P) — the decomposition the D2i
partial-centre projection probe lives on.

**Worked instrument example.** mask-and-preserve cell projection at density ρ is exactly
a coordinate-projection P_C onto the changed-coordinate subspace; a_U is accuracy on the
complement subspace — the Art 11 metric split IS the idempotent decomposition
(range = a_C, kernel = a_U). D2i selected only range-points, hence a_U
"structurally undefined" — the linear-algebra name for the D2i confound.

**CLASS-MATH row:** `INV-M2 FIXEDPOINT-SPACES · ker(F−I) & projection decomposition · worked: D2i mask-and-preserve = coordinate projection`.

## Module M3 — Projection operators & idempotence

**Definition.** P linear, P²=P. Nonzero idempotents are never nilpotent; σ(P)⊆{0,1}.

**Instrument tie-in.** The curvature-gradient-sink second rule composes a projection
with a contraction; composition P∘T still has Fix(P∘T) = Fix(T)∩range(P) — the
D2K balanced-selection design is sampling from BOTH fix-spaces simultaneously
(hence the |C|≥2 ∧ |U|≥2 feasibility floor in `XCOM-D2K-DESIGN-FEASIBILITY.json`).

**CLASS-NN row:** `INV-M3 IDEMPOTENCE · σ(P)⊆{0,1}; Fix(P)=range(P) · worked: D2K two-fix-space sampling`.

## Module M4 — Equivariance

**Definition.** F equivariant under G: F(g·x)=g·F(x). Then Fix(F) is G-invariant:
x∈Fix(F) ⇒ g·x∈Fix(F). Consequence: fixed-point membership is constant on orbits —
why the sweep can sample ONE representative per orbit-symmetric grid family and read
all of them (sample efficiency with a proof).

**Counterexample taught.** Non-equivariant perturbations break orbit-constancy: adding
a position-dependent bias b(x) makes F(g·x)=gF(x)+b(x)−g·b(x) — the model's positional
encoding asymmetries are exactly this failure mode; predicts the measured rot90-orientation
exposure (h-rot90 needed the orientation note).

**CLASS-NN row:** `INV-M4 EQUIVARIANCE · Fix(F) G-invariant; orbit-constant membership · worked: rot90 orientation exposure = broken equivariance`.

## Module M5 — Operator composition

**Chain factorization.** Fix(F_k∘…∘F_1) ⊇ Fix(F_i) ∀i, and equality under commuting
idempotents. Grid pipelines are compositions; the layer_chain receipt field
(prev-sha16→sha16 chains on D-series receipts) is the BOOKKEEPING of the same
factorization — each probe adjusts one factor and the chain receipts the
restricted fix-space.

**CLASS-MATH row:** `INV-M5 COMPOSITION · Fix of chains; commuting reductions · worked: SCF rule-7 layer_chain = factorized evidence chain`.

## Module M6 — Measurement semantics & counterexamples

Content is `XCOM-MEASUREMENT-METRIC-SEMANTICS.json` (metric registry) + its three
taught counterexamples:
1. **Averaging counterexample** (a_B vs weighted): a grid with |C|=1, |U|=8 shows
   a_B = (a_C+a_U)/2 but weighted = (a_C+8a_U)/9 — same data, numbers far apart.
2. **Retention counterexample** (aggregate vs item): the D1 1/6 aggregate contained
   ZERO retained items — proof by transition matrix that aggregate ratio ≠ retention.
3. **Falsifier counterexample** (numerical correctness ≠ validity): the XXVII
   recalculation was arithmetically right and scientifically unusable for rho50.

**CLASS-STAT/CLASS-EPI rows:** `INV-M6 METRIC-SEMANTICS · denominator discipline + 3 counterexamples`.

---

**No-claim boundary.** Mathematical theorems above are classical. NO neural-competence
claim is made from them (Art 23: mathematical validity ≠ neural competence). All
"instrument worked examples" reference receipts that exist in the D-series or sweeps;
nothing here requires new runs.
