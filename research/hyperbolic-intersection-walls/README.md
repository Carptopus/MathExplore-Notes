# Local comparison and equality for intersections of hyperbolic balls

Carptopus · 2027-01-01 · v0.1-beta · English preprint · Internally audited; external review pending

Public preprint v0.1-beta, 1 January 2027:
[Version DOI](https://doi.org/10.5281/zenodo.25864047) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25864046) ·
[Public package](https://github.com/Carptopus/MathExplore-Notes/tree/ba3c38d4bfc6d7ccf0d1354ed40bc526da22b949/research/hyperbolic-intersection-walls).

[PDF](hyperbolic-intersection-walls.pdf) · [TeX source](hyperbolic-intersection-walls.tex) ·
[BibTeX](CITATION.bib)

## The question

Consider a finite labelled configuration in real hyperbolic space of dimension
at least two. An expansion changes the centers from $P$ to $Q$ so that every
pairwise hyperbolic distance is nondecreasing:
$$
\operatorname{dist}(P_i,P_j)\le\operatorname{dist}(Q_i,Q_j)\qquad(i<j).
$$
No continuous motion between the endpoints is assumed. Each label keeps the
same radius at $P$ and $Q$, although the radii may differ between labels.

Assume that the initial common intersection has nonempty interior and that
every ball is necessary: deleting any one ball strictly enlarges the
intersection. Inside the intersection, assign each point to a ball maximizing
the ratio $\cosh d_i/\cosh R_i$, where $d_i$ is the distance to center $i$
and $R_i$ is its radius. A positive-area wall is a pair that ties for the
maximum on an open part of such a two-ball interface. The paper compares
intersection volumes at the original radii and under simultaneous reductions
of the normalized hyperbolic cosines
$\cosh R_i\mapsto \cosh R_i/\sqrt m$, $m\ge1$; a threshold below $1$ gives
an empty ball.

## Main results

**Theorem 1.1 (Equality under preservation of walls).** If the expansion
preserves the center distance in every positive-area wall, then the
intersection volumes at $P$ and $Q$ agree for every $m\ge1$. For each fixed
$m>1$, the equality persists under small perturbations of the radii.
Conversely, in dimension three, equality along the entire shrinking curve
forces every positive-area wall to be preserved. The converse concerns the
whole curve, not equality at one isolated radius.

**Theorem 1.2 (Fixed initial data).** Fix the initial configuration in any
dimension at least two. There is an $\epsilon>0$ such that every expansion
whose hyperbolic-cosine distance increments satisfy
$\Delta_{ij}\le\epsilon$ on all closed contact pairs has nonincreasing
intersection volume for every $m\ge1$. At the original scale $m=1$, the
decrease is strict exactly when a positive-area wall grows. No separate
smallness assumption is imposed on increments outside the closed contacts.

**Theorem 1.3 (Varying initial data in dimension three).** At a reference
configuration, suppose the active center vectors are linearly independent on
the unit shell, and every subset of at most four active center vectors is
linearly independent wherever the boundary witness has mass greater than
one. There is a neighborhood of the reference configuration and an
$\epsilon>0$ such that small hyperbolic-cosine increments on the reference
positive-area walls and unit-shell contacts imply nonincrease of volume at
the original scale throughout that neighborhood. Strictness is forced by
growth of a positive-area wall; growth of a unit-shell-only contact alone
does not assert strictness. Adjacency patterns may change.

## Why the outer boundary does not suffice

A five-ball example in hyperbolic three-space keeps every contact pair on
the initial outer boundary tight under an expansion, yet strictly decreases
the intersection volume. Three fixed balls form the outer intersection
while two smaller balls meet along its interior. Reflecting one small center
across the axis preserves its distances to the three fixed centers and
increases only the distance between the two small centers. The resulting
loss occurs at an interior positive-area wall that is not visible on the
outer boundary. Thus checking only boundary contacts cannot support the
equality or monotonicity conclusions.

## Relation to earlier work and scope

The comparison is local either around the prescribed initial family or
around a reference configuration satisfying the stated independence
conditions. It does not require a monotone motion between the endpoints. The
short retreat used in the proof starts near an admissible endpoint and makes
only the growing closed contacts slightly smaller; it does not connect an
arbitrary expansion back to its initial configuration.

The [nine-point construction](../hyperbolic-leapfrog/README.md) concerns the
existence of monotone motions, whereas the [six-ball theorem](../hyperbolic-six-balls/README.md)
and the [large-ball comparison](../hyperbolic-large-balls/README.md) concern
volume comparisons at arbitrary fixed expansions. The present paper allows
arbitrarily many balls and arbitrary radii, but its fixed-data monotonicity
result is local in the hyperbolic-cosine increments of the closed contacts.
Its nonlocal equality statement assumes that every positive-area wall is
preserved.

This preprint does not resolve the general Kneser–Poulsen conjecture for
hyperbolic intersections or establish a comparison for arbitrary expansions
in dimensions above three. No priority claim beyond the stated literature
comparisons is made.

## Proof and frozen files

The package contains the frozen seventeen-page PDF and its self-contained TeX
source. The paper is analytic; no verification code or data archive is part
of this release. The exact identities are:

- `hyperbolic-intersection-walls.pdf` — 162401 bytes, SHA-256
  `559E2EE7FCE3069C28975F6C0FC9A8503E118235336874B29C78691484408222`.
- `hyperbolic-intersection-walls.tex` — 61034 bytes, SHA-256
  `6C6AF9F7CBDD7F42CBC58066A640242E69B90532D63FCBD408D4092C63B1615E`.

The TeX source and PDF were frozen before public release and are unchanged
by DOI backfill.

## Scope and limitations

This is a preprint. It passed project-internal mathematical and artifact
checks within their stated scopes, but external mathematical review and
formal peer review are pending. The main local theorem has a
configuration-dependent smallness threshold and gives no reduction of an
arbitrary large expansion into controlled steps. The three-dimensional
varying-data result concerns the original scale only.

## License, use and AI assistance

The public package—including the PDF, TeX source, documentation and citation
information—is licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
It may be shared and adapted for any purpose with appropriate attribution, a
link to the license and an indication of changes; no warranty is given.

OpenAI Codex was used for AI-assisted research and writing, including
mathematical exploration, drafting and checking. OpenAI Codex is not an
author. This preprint has not undergone external peer review.

## Version history

- **v0.1-beta (current).** Public preprint, 1 January 2027. Establishes the
  local hyperbolic intersection comparisons, the characterization by
  positive-area walls, and the three-dimensional varying-data result.
