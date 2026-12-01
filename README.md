# riemann-venue

A machine-checked research workspace around the finite-place spectral geometry
of divisibility: the normalized gcd kernel, its boundary behavior at the
critical exponent `σ = 1/2`, and the instruments that geometry turns out to
need — including the first formalization of Kakutani's dichotomy for infinite
product measures known to us in any proof assistant.

**The current question:** Can we explain the sign of the completed Weil
functional from its prime, Gamma, and pole terms, without using the location
of the zeta zeros?

- **Known externally:** the [verified RH theorem](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) implies nonnegativity. This repository does not prove or import RH.
- **Proved in this checkout:** the place terms assemble to the zero sum on smooth compact tests, and `completedBoundarySmoothCorePositivity_of_RH` gives the implication from RH. The implication is checked here; its premise comes from elsewhere.
- **Sought directly:** an arithmetic reason the prime subtraction cannot outweigh the other terms. The [one-prime pilot](notes/one-prime-balance.md) gives a paper proof for two narrow packets, not the general result.

The [December afterword](essay/afterword-2026-12-01.md) makes the argument;
the [research changelog](CHANGELOG.md) records why it changed.

**Why a mathematician can skip the trust question.** Correctness here does
not rest on trusting any author, human or artificial. The Lean 4 proofs are
checked by the kernel against a pinned Mathlib; CI enforces a zero-`sorry`
policy; the main theorems carry axiom audits (`propext, Classical.choice,
Quot.sound`); the numerics are deterministic scripts with committed outputs.
The collaboration story (below) is about discovery, not validity.

## Claims at a glance

This is the short reader's map. It is deliberately coarser than the
[artifact-by-artifact status ledger](docs/status-ledger.md).

| Category | What the repository supports |
|---|---|
| **Proved in Lean** | The gcd kernel's finite positivity and infinite prime-torus spectral representation; both directions of Kakutani's dichotomy; the product-Poisson phase change exactly at `σ = 1/2`; the exact translated Hellinger boundary coefficient and absolutely convergent cosine finite part; the completed Weil explicit formula on the smooth compact core; independent assembly of its scalar place value from typed boundary channels; the primorial Rayleigh upper bound; and failure of the direct length-side limit. |
| **Computed** | Reproducible finite spectra and Euler-shadow experiments; Hellinger-threshold and radial-derivative experiments; and large-window numerical evidence for the bottom spectral edge and reciprocal-edges law. Computation is evidence, not proof. |
| **Open here** | A general place-side proof of positivity independent of zero locations; no-leak mode semantics; the sharp bottom-edge corridor; and the mechanism and constant behind the reciprocal-edges law. |

## Main results (machine-checked)

All in Lean 4 against pinned Mathlib; declaration names are exact.

**Kakutani's dichotomy (1948), both directions, arbitrary index types** — to
our knowledge its first formalization in any proof assistant:

- `MeasureTheory.Measure.infinitePi_mutuallySingular` — vanishing Hellinger
  affinity product ⟹ mutual singularity of infinite product measures
  (`RiemannVenue/Kakutani/Singular.lean`; cylinder squeeze + Borel–Cantelli).
- `MeasureTheory.Measure.infinitePi_absolutelyContinuous_of_summable` —
  summable deficits ⟹ absolute continuity, with two-sided corollaries
  (`RiemannVenue/Kakutani/Equivalence.lean`; no martingales, no Lp theory).
- Supporting instruments new to the formal literature: the Hellinger affinity
  with `H = 0 ↔ ⟂ₘ` (`Kakutani/Affinity.lean`), `pi_withDensity`
  tensorization and a lintegral product-Fubini (`Kakutani/FiniteProduct.lean`),
  and a hypothesis-light Bochner window-factorization over `infinitePi`
  (`Kakutani/SpectralMeasure.lean`).

**The phase boundary of the divisibility geometry:**

- `RiemannVenue.Kernels.poissonProduct_dichotomy`
  (`RiemannVenue/Kakutani/PoissonDichotomy.lean`) — the family of product
  Poisson measures over the primes, at ratios `a_p = p^{-σ}`, is mutually
  singular with product Haar **iff `σ ≤ 1/2`** and equivalent to it
  **iff `σ > 1/2`**. The type change happens exactly at the critical exponent,
  endpoint on the singular side.

**The gcd kernel, three faces, one object:**

- *Overlap*: `normalizedGcdKernel_posSemidef` — `K(m,n) = gcd(m,n)/√(mn)` is
  positive semidefinite at every truncation (`Kernels/Positivity.lean`), via
  the Gram factorization `[gcd] = B·diag(φ)·Bᴴ` (`Kernels/GCD.lean`);
  `kappa_posSemidef` extends this to a positive-definite function on `ℚ₊^×`
  (`Kernels/Kappa.lean`).
- *Response*: `response_eq_poisson` — the two-sided sum
  `∑_{k∈ℤ} ξ_k e^{ikθ} ξ_k` with `ξ_k = (√a)^{|k|}` **is** the Poisson kernel
  (`Kernels/Response.lean`).
- *Spectrum*: `integral_character_infinitePoisson_half_eq_kappa` — κ is the
  Fourier coefficient of the product Poisson measure on the **infinite**
  prime torus (`Kakutani/SpectralMeasure.lean`).

**A new theorem, found inside this program:**

- `RiemannVenue.Kernels.primorial_rayleigh_upper_bound`
  (`Kernels/PrimorialBound.lean`) — an explicit Möbius-signed vector on
  primorial divisors achieves Rayleigh quotient `∏_{p∈S}(1 − p^{-1/2})` for
  the gcd kernel, giving `λ_min(K_N) ≤ exp(−(2+o(1))√(log N)/log log N)`.
  Conjectured from computed eigenvector portraits, derived on paper, validated
  numerically to `4×10⁻¹⁵`, then machine-checked
  (see `notes/lambda-min-upper-design.md` and `notes/lambda-min-rate.md`).

**The program's own negative result, machine-checked:**

- `not_summable_kappa_consecutive` (`Venue/NonRadon.lean`) — the direct
  length-side limit of the finite Euler shadows fails to be Radon; the
  accompanying essay's "False as stated" table row, verified with the same
  rigor as its positive claims.

Further instruments (moment identities, strict Hellinger deficit, the
criterion bridge `∑_p(1−H(p^{-σ})) < ∞ ⟺ σ > 1/2`, the exact translated
Hellinger asymptotic at the boundary, the absolutely convergent half-balanced
cosine finite part, the Liouville conjugation identity, finite Möbius
inversion, Zeta/Tate anchors onto Mathlib) are indexed row-by-row in the
[status ledger](docs/status-ledger.md).

## The chain

The program's spine, arrow by arrow, each with its artifact:

```
Gram positivity              normalizedGcdKernel_posSemidef, kappa_posSemidef
  → prime-torus spectrum     integral_character_infinitePoisson_half_eq_kappa
  → log-scale boundary       poissonProduct_dichotomy
                             (and the failed direct crossing, machine-checked:
                              not_summable_kappa_consecutive)
  → finite response          response_eq_poisson, hasSum_primeShadow
  → logarithmic derivative   hasDerivAt_sum_primePower_terms
                             (lands exactly on primePowerSideTruncated)
  → completed Weil dist.     completedWeilExplicitFormulaOnSmoothCore_proved
  → boundary Cauchy value    completedBoundaryCauchyValueIdentified
  → Weil positivity          follows from external RH via the local implication;
                             no general intrinsic proof here
```

Every arrow through boundary-value identification is machine-checked. The
historical separator project studied the converse: could positivity detect a
hypothetical off-line zero? Its conditional estimates remain available. That
is a different task from explaining why the place terms have the right sign.
The [boundary proof surface](docs/boundary-proof-surface.md) separates stable
endpoints, conditional compilers, exploratory workbenches, and open contracts.

## Open problems posed by this repository

Two finite-kernel questions and the separate completed-functional question:

1. **The bottom-edge corridor**: `−log λ_min(K_N) = (log N)^{1/2+o(1)}` is
   now derived (paper-math, claim-labeled), the two walls a corridor of
   relative width `√(log log N)`; the surviving open problem is the corridor
   itself. The data (exact sparse spectra to `N = 1.3×10⁷` via the Möbius
   inverse) reject `c/(log N)²` and the product-family barrier law, the pure
   `exp(−c√(log N))` law is excluded, and every product-type test family is
   provably insufficient — the minimizer entangles across primes. See
   `notes/lambda-min-rate.md`, `notes/lambda-min-lower-attack.md`,
   `notes/perron-vector-attack.md`.
2. **The reciprocal-edges law**: `λ_min·λ_max ≈ 0.389` constant over five
   decades of `N`. The Liouville conjugation identity
   (`Kernels/LiouvilleConjugation.lean`) provides the underlying symmetry
   (Poisson reciprocity `P_a(0)·P_a(π) = 1`); the constant is its truncation
   deficit. See `notes/lambda-min-upper-design.md`.
3. **Intrinsic boundary positivity.** On a real smooth compact autocorrelation,
   the completed functional is `pole + 2 × Gamma − prime powers`. The prime
   weights come from divisibility; the sign on this entire test space is not
   yet explained here without RH. See the [research program](docs/research-program.md)
   for what the first restricted result does and does not tell us.

## Where to start

- **Mathematicians**: this README, then [docs/status-ledger.md](docs/status-ledger.md)
  (every claim, its status, its artifact), then the Lean files named above.
  `notes/kakutani-design.md` shows the design-then-verify method the
  formalizations were built with.
- **Non-specialists**: [docs/tour.md](docs/tour.md) — a plain-language
  walkthrough of what this repository is, what was found, and why the number
  1/2 keeps appearing.
- **Interpretation and process**: `notes/formalization-findings.md` —
  what building the record revealed, kept honest as it grew (including our
  own corrected overclaims).

## Verification

All of these run in CI (`.github/workflows/ci.yml`):

```bash
# Lean: full build against pinned Mathlib, and the sorry guard
lake exe cache get && lake build
grep -rn "sorry\|admit" RiemannVenue/ RiemannVenue.lean && exit 1

# Notebooks: validate and execute top-to-bottom
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/check_notebooks.py --execute
.venv/bin/python scripts/export_figures.py

# Exhibits
typst compile exhibits/exhibit-sheets.typ exhibits/exhibit-sheets.pdf

# Hygiene
git diff --check
```

Toolchain: Lean 4 (`lean-toolchain`), Mathlib pinned in `lake-manifest.json`.
The current RC pin is inherited from that exact Mathlib revision; its rationale
and the stable-upgrade gate are recorded in
[docs/toolchain-policy.md](docs/toolchain-policy.md).

### Amp orbs

`.agents/setup` installs the pinned Lean toolchain, fetches the Mathlib compiled
cache without changing `lake-manifest.json`, installs `requirements.txt` in a
Python 3.11 `.venv`, and installs Typst and Liberation fonts. Amp snapshots these
dependencies for reuse; repeated setup runs retain installed tools and caches.
The full proof build and long-running numerical experiments are not startup
steps. No secrets or backing services are required.

New login shells inside this checkout automatically expose Lean, Typst, and
the Python virtual environment. Run `lake build` and the verification commands
above as needed. `.agents/resume` only checks tool availability, with no installs
or network access. To repair missing dependencies, rerun `.agents/setup` from
the repository root. Setup changes must reach the project's default branch
before fresh orbs can use them.

## Repository map

- `RiemannVenue/` — Lean 4 formalizations: `Divisibility/` (finite poset,
  Möbius inversion), `Kernels/` (the gcd kernel's three faces and its
  spectral instruments), `Kakutani/` (the dichotomy and its applications),
  `Zeta/`, `Tate/` (anchors onto Mathlib), `Weil/`, `Venue/` (the honestly
  fenced statements layer).
- `notebooks/`, `scripts/`, `figures/` — deterministic computational
  experiments with committed outputs.
- `notes/` — mathematical notes: designs, findings, open-problem dossiers.
- `docs/` — status ledger, glossary, research program, tour.
- `exhibits/`, `artifacts/` — exhibit sheets and committed reproducibility
  artifacts for longer-running numerical notes.
- `essay/` — the second-edition motion, its filing PDF, claim-to-artifact
  map, and the dated afterword.

## Context: the essay

Daniel Rodriguez's [second-edition motion](essay/a-motion-to-change-venue.md)
argued for approaching RH as a boundary-positivity problem. It is preserved
as written. The [December afterword](essay/afterword-2026-12-01.md) asks what
that geometry can explain now that the zero locations are known.

> Cancellation does not know its sign until it is represented as length.

## Authorship and collaboration

This repository was created by **Daniel Rodriguez**, in collaboration with
three AI systems, credited here with their roles:

- **Claude Fable 5** (Anthropic) — co-developed the Lean formalizations,
  computational experiments, and research notes in interactive sessions,
  under Daniel's direction and scope decisions throughout.
- **GPT 5.5 Pro** (OpenAI) — provided feedback on the accompanying essay and
  on the repository's initial outline.
- **OpenAI Codex** — assisted with repository maintenance, pull-request
  preparation, reproducibility checks, and review passes during the later
  formalization-review cycle.

All mathematical content is machine-checked or explicitly labeled otherwise;
correctness rests on the Lean kernel and the reproducibility scripts, not on
trust in any author, human or artificial. See `CITATION.cff` for citation.
