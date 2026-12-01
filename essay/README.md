# Essay

The essay — *A Motion to Change Venue for the Riemann Hypothesis* — motivates
this repository. The repository is Lean-first: the essay argues, the record
checks.

**Current argument:** [Afterword, December 1, 2026](afterword-2026-12-01.md).
It explains why the truth of the sign and an arithmetic explanation of it
are now different research questions.

**Historical edition:** [the second-edition motion](a-motion-to-change-venue.md)
and its [claim-to-artifact map](motion-to-change-venue.md) speak from the
pre-November project. Read them as filed, not as a statement of today's frontier.

**Typst edition:** `motion.typ` (with `motion-template.typ`, which extends
`../exhibits/template.typ`) typesets the second-edition motion in the
exhibit-sheet docket identity; `motion.pdf` is the filing artifact. The
markdown remains the source of record: `motion.typ` is synced to it
manually, one sync per revision batch, and never edited ahead of it.
Compile from the repository root so the cross-directory import resolves:
`typst compile --root . essay/motion.typ essay/motion.pdf`.

The [research changelog](../CHANGELOG.md) links the exact pre-pivot tree.
The afterword is separate; it does not revise the historical Markdown, Typst,
or PDF editions.
