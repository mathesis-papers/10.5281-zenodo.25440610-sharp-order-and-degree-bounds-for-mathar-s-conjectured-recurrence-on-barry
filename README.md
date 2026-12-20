# Sharp order and degree bounds for Mathar's conjectured recurrence on Barry's Catalan diagonals

**Authors:** Haobo Ma, Wenlin Zhang

We prove Richard J. Mathar's conjecture in OEIS A117187 (revision 9, third Formula line, 10 December 2011) for every n ≥ 3 by reducing the recurrence to the binomial coefficients in Paul Barry's Catalan convolution (2012, Example 14, p. 19). Up to scale, Mathar's four-term relation is the unique recurrence of order at most three and degree at most two. We determine the dimension of the recurrence space for every order and degree bound when each binomial coefficient is repeated any fixed number of times. We also prove Mathar's two row-sum conjectures.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25440611](https://doi.org/10.5281/zenodo.25440611)
- Concept DOI: [https://doi.org/10.5281/zenodo.25440610](https://doi.org/10.5281/zenodo.25440610)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [mathar-2011-a117187-recurrence](https://mathesis-omega-research.apps.chrono-ai.fun/papers/mathar-2011-a117187-recurrence?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sharp order and degree bounds for Mathar's conjectured recurrence on Barry's Catalan diagonals. Mathesis, version 3. https://doi.org/10.5281/zenodo.25440611

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c041874f4640568d7ab9fc8f5108761372dfd605/D5/S3/Constants/Moments/A117187MatharRecurrence.lean#L165) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c041874f4640568d7ab9fc8f5108761372dfd605/D5/S3/Constants/Moments/A117187MatharRecurrence.lean#L165) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c041874f4640568d7ab9fc8f5108761372dfd605/D5/S3/Constants/Moments/A117187MatharRecurrence.lean#L165) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c041874f4640568d7ab9fc8f5108761372dfd605/D5/S3/Constants/Moments/A117187MatharRecurrence.lean#L165) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c041874f4640568d7ab9fc8f5108761372dfd605/D5/S3/Constants/Moments/A117187MatharRecurrence.lean#L165) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
