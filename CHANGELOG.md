# Research changelog

This records changes of question and evidence. The [status ledger](docs/status-ledger.md) records individual claims.

## 2026-12-02 — Test the divisibility square against the completed value

The [coefficient-matched square](notes/divisibility-square-comparison.md) exceeds the whole completed value on the certified width-3/8 witness. A positive square plus a nonnegative remainder cannot work with this choice. The note compares existing positivity proofs and isolates the interaction inequality a different divisor construction would have to explain.

## 2026-12-01 — Widen the packets without adding primes

- The [four-width experiment](notes/one-prime-widening.md) separates weights certified for every test from weights surviving a finite search. At width 3/8, decreasing the arithmetic coefficient by 5% is provably safe; increasing it by 5% gives a numerical negative witness. This is evidence of sensitivity, and a proof against uniqueness on this support.
- **Follow-up:** the [fixed-witness certificate](notes/one-prime-widening.md#a-certified-sign-change-on-the-same-test) now proves that the same test scores above +0.0200 at the arithmetic weight and below −0.0041 at the 5% increase. Only this comparison has been upgraded, not the entire numerical search.

## 2026-12-01 — From locating the zeros to explaining a sign

- **External result.** Alpöge and Claude released a formal proof of Mathlib's `RiemannHypothesis` on November 20. See the [Lean FRO/Mathlib statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) and [independent checks of Sernau's shorter editions](https://math.mit.edu/~drew/shortgrh/). [Liu's November 27 preprint](https://arxiv.org/abs/2611.38136) is a written reconstruction; the kernel checks are of the formal proofs, not the preprint.
- **Consequence here.** Our existing `completedBoundarySmoothCorePositivity_of_RH` supplies the implication. Thus the sign follows mathematically. This checkout neither imports the external theorem nor claims to have checked the composition across toolchain pins.
- **Change of direction.** Ask how the prime, Gamma, and pole terms give the sign *before* identifying their sum with a sum over zeros. The [one-prime pilot](notes/one-prime-balance.md) gives a restricted paper proof and a numerical control, not a new global theorem. The separator campaign remains reproducible; it is no longer the active project. The Kakutani and gcd-kernel results do not change.
- **Historical baseline.** [Last pre-pivot tree](https://github.com/idolum-ai/riemann-venue/tree/adb7165ed782316107b7e02da0d7f16da156866d). The [second-edition motion](essay/a-motion-to-change-venue.md), its Typst source, and its PDF are preserved. Read the [dated afterword](essay/afterword-2026-12-01.md) for the revised argument.
