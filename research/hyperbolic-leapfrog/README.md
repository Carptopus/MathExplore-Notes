# A nine-point counterexample to the hyperbolic leapfrog conjecture

Carptopus · v0.1-beta · English preprint · Internally audited; external review pending

Public preprint v0.1-beta, 30 December 2026:
[Version DOI](https://doi.org/10.5281/zenodo.25782819) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25782818) ·
[First public package](https://github.com/Carptopus/MathExplore-Notes/tree/9e96db4ae6be85a7cc6e6f9f857793225bc83939/research/hyperbolic-leapfrog).

[PDF](hyperbolic-leapfrog.pdf) · [TeX source](hyperbolic-leapfrog.tex) ·
[BibTeX](CITATION.bib)

## The question

For a labelled configuration $P=(p_1,\ldots,p_n)$ in a hyperbolic space
$\mathbb H^d$, let $D(P)$ be its vector of pairwise distances. An expansion
$P\to Q$ has $D(P)\le D(Q)$ coordinate by coordinate and is strict when every
inequality is strict. A continuous monotone motion must therefore trace a
continuous path inside the coordinatewise box
$$
\mathcal B(D(P),D(Q))
=\{z:D(P)_{ij}\le z_{ij}\le D(Q)_{ij}\}.
$$

Connelly's hyperbolic leapfrog conjecture asks for an analytic motion in
$\mathbb H^{2d}$ between two configurations in $\mathbb H^d$ with monotone
squared chords, equivalently monotone distances. The question immediately
following it asks whether a continuous monotone motion exists in some finite
hyperbolic dimension. Belk's formulation asks the corresponding question for
expansions in an ambient space of dimension $N\ge d$. The present paper
studies the case in which every pairwise distance is required to be
nondecreasing.

## Main results

A continuous motion in any $\mathbb H^m$ with $m\ge2$ which does not shorten
any distance induces a continuous path in the set of realizable distance
matrices intersected with the box of its endpoints. The paper proves that
such a path is impossible for the following explicit expansion.

**Theorem 1.1.** There are two configurations $P,Q$ of nine distinct points
in $\mathbb H^2$ with $D(P)\le D(Q)$ and $D(P)\ne D(Q)$ such that
$$
\mathcal D_9\cap\mathcal B(D(P),D(Q))=\{D(P),D(Q)\},
$$
where $\mathcal D_9$ denotes the distance matrices realizable by nine labelled
points in any finite hyperbolic dimension. The two configurations in the
construction are obtained by holding five points fixed and applying a
hyperbolic isometry to the other four. Within each group all distances are
unchanged; among the twenty cross distances, eight are unchanged and twelve
strictly increase. Even allowing arbitrary finite ambient dimension, no
third realizable distance matrix lies in their coordinatewise box. Thus these
two endpoints admit no continuous monotone motion in any finite-dimensional
hyperbolic space. In particular, the construction gives a negative answer
to Connelly's conjecture and the continuous-motion question following it,
as formulated in the paper.

**Theorem 1.2.** For every $d\ge2$ and $n\ge9$, there is a nonempty open set
of pairs $(P,Q)\in(\mathbb H^d)^n\times(\mathbb H^d)^n$, in general position
at each endpoint, such that $P\to Q$ is a strict expansion and there is no
continuous path from $D(P)$ to $D(Q)$ in
$\mathcal D_n\cap\mathcal B(D(P),D(Q))$. The path is not assumed to be
monotone, and in this theorem other realizable matrices in the box are
allowed; the obstruction is the absence of a continuous path connecting the
two endpoints.

The second theorem is obtained from the nine-point example by adding fixed
points on a geodesic segment and then using a small radial expansion about a
base point. Compactness of the set of nine-point distance matrices in any
fixed finite dimension, together with isolation of the two endpoints, makes
the no-path property persistent under small perturbations.

## Proof mechanism

The proof uses the hyperboloid model with Lorentz form
$[x,y]=x_0y_0-\sum_{k\ge1}x_ky_k$. The explicit isometry is specified by
$(t,x,y)\mapsto((5t+4x)/3,(4t+5x)/3,-y)$. If a realizable intermediate
distance matrix existed in any finite dimension, equality of the within-group
distances would align each rigid group by a Lorentz isometry. Projecting the
second group back to the span of the first gives an operator $K$ satisfying
$[Kx,Kx]\ge[x,x]$ in the negative-definite orthogonal complement. The
coordinatewise bounds on the cross distances of the four moved points
force $K=I+sT$ with $0\le s\le1$, where $T=g-I$ is the displacement of the
explicit isometry.
For $x$ with $Tx$ a nonzero multiple of the timelike vector $(1,0,0)$, the
identity
$$
[Kx,Kx]-[x,x]=-s(1-s)[Tx,Tx]
$$
is strictly negative for $0<s<1$, a contradiction. At $s=0$ or $s=1$ the
original two endpoints are recovered.

## Relation to earlier work and scope

A related Euclidean construction is the rigid polar incidence family of Wu
and Peng, *Kneser--Poulsen lift obstructions and rank thresholds*,
[doi:10.5281/zenodo.25174050](https://doi.org/10.5281/zenodo.25174050),
Section 4. Their 24- and 26-label examples in $\mathbb R^3$ have only the two
endpoint distance matrices in the corresponding Euclidean box and admit no
continuous contraction in $\mathbb R^5$. That is a dimension bound rather
than an obstruction in every dimension. The present paper uses the same
general type of linear constraint from rigid groups and eigenline arguments,
but the displacement operator has a timelike vector in its image in the
hyperbolic setting, forcing the projection inequality to fail at every
interior parameter.

The result concerns simultaneous monotone motions of labelled point
configurations in hyperbolic space. It does not address the minimum number
of points, and it does not disprove the Kneser--Poulsen volume comparison.
No priority beyond the stated comparison with earlier work is claimed.

## Proof and frozen files

The public manuscript package consists of the frozen five-page PDF and its
self-contained TeX source. No verification code or archive is part of this
release; the result is a proof with an explicit finite-dimensional
construction. The exact identities are:

- `hyperbolic-leapfrog.pdf` — 76639 bytes, SHA-256
  `D6DE2D2ED44385F77A76FFD98DC9EB72CEB8C2589D9570E16618D73B7627508D`.
- `hyperbolic-leapfrog.tex` — 16819 bytes, SHA-256
  `F3AC4871FD659F80599192608611C285D608C7CF7040875D698A0F2334719A9B`.

The TeX file is self-contained and was compiled with Tectonic 0.17.0. The
PDF and source were frozen before release and are not changed by DOI
backfill.

## Scope and limitations

This is a preprint. It passed project-internal mathematical and artifact
checks, but external mathematical review and formal peer review are pending.
The theorem answers the monotone-motion formulation for the stated
hyperbolic setting; it does not turn the separate Kneser--Poulsen volume
question into a volume counterexample. The open-set statement concerns
pairs of configurations in every dimension $d\ge2$ and for every $n\ge9$,
not a claim that nine is minimal.

## License, use and AI assistance

The public package—including the PDF, TeX source, documentation and
citation information—is licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
It may be shared and adapted for any purpose with appropriate attribution,
a link to the license and an indication of changes; no warranty is given.

OpenAI Codex was used for AI-assisted mathematical research, drafting and
checking. Carptopus is the sole author and is responsible for the claims,
proofs, text and final manuscript. Codex is not an author or a responsible
author.

## Version history

- **v0.1-beta (current).** Initial public release, 30 December 2026.
  Establishes the rigid nine-point hyperbolic-plane expansion, exclusion of
  all intermediate realizable distance matrices in any finite dimension,
  and the corresponding open sets of strict expansions without a continuous
  path.
