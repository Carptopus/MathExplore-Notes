# Large balls and intersection volume under expansions in hyperbolic three-space

Carptopus · 2027-01-01 · v0.1-beta · English preprint · Internally audited; external review pending

Public preprint v0.1-beta, 1 January 2027:
[Version DOI](https://doi.org/10.5281/zenodo.25862939) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25862938) ·
[Public package](https://github.com/Carptopus/MathExplore-Notes/tree/8dede84f86a4a1801a103c2b39ce3acbfc388852/research/hyperbolic-large-balls).

[PDF](hyperbolic-large-balls.pdf) · [TeX source](hyperbolic-large-balls.tex) ·
[BibTeX](CITATION.bib)

## The question

Let $P=(P_1,\ldots,P_n)$ and $Q=(Q_1,\ldots,Q_n)$ be labelled configurations
in real hyperbolic three-space $\mathbb H^3$ of curvature $-1$. An expansion
$P\to Q$ satisfies
$$
\operatorname{dist}(P_i,P_j)\le \operatorname{dist}(Q_i,Q_j)
\qquad(i<j).
$$
No continuous motion between the endpoints is assumed, and distances may be
preserved.

For fixed nonnegative radii $r_i$, place a closed ball of radius $r_i$ at each
$P_i$ and at each $Q_i$. Let $U_P,U_Q$ be the volumes of the unions and
$V_P,V_Q$ the volumes of the common intersections. The Kneser–Poulsen
comparisons ask when an expansion forces
$$
U_P\le U_Q,\qquad V_P\ge V_Q.
$$
The paper studies large-radius comparisons for arbitrary finite ball counts
and quantitative bounds for the common intersection at arbitrary radii.

## Main results

**Theorem 1.1.** Fix an expansion $P\to Q$ and positive weights $a_i$. For
all sufficiently large $L$, the balls
$$
\cosh r_i=L a_i
$$
have nondecreasing union volume and nonincreasing common intersection volume.
The scale threshold may depend on $P$, $Q$ and the weights; no uniform radius
threshold is asserted. This includes all sufficiently large equal balls for
every fixed expansion.

For each of the two comparisons separately, equality of the leading
large-scale terms is equivalent to equality of the corresponding volumes at
every positive scale. When the leading-term comparison is strict, the volume
comparison is eventually strict. These statements impose no upper bound on
the number of balls or on the number of preserved distances.

**Theorem 1.2.** Keep arbitrary finite nonnegative radii fixed and put
$$
K_X(t)=\bigcap_i B(X_i,r_i+t),\qquad
W_X(t)=\operatorname{vol}K_X(t),\qquad
V_X=W_X(0).
$$
Define
$$
B_X=\lim_{t\to\infty}\frac{2}{\pi}e^{-2t}W_X(t).
$$
For a single finite nonempty family with $V_X>0$, one has $B_X>1$ and
$$
D(B_X)\le V_X\le U(B_X),
$$
where
$$
U(B)=\pi\left(\frac B2-\frac{1}{2B}-\log B\right),\qquad
D(B)=
\begin{cases}
0,&1<B\le2,\\
\pi\left(\frac B2-1-\log\frac B2\right),&B\ge2.
\end{cases}
$$
At each fixed $B_X>1$, these are the infimum and maximum over such single
families.

For every expansion with the radii fixed label by label,
$$
V_Q-V_P<\pi(1-\log 2).
$$
If $V_Q>0$, then $1<B_Q\le B_P$ and
$$
V_Q-V_P\le U(B_Q)-D(B_P).
$$
The single-family bounds are sharp at each fixed $B$. Their sharpness does
not establish optimality of the paired estimate for configurations related
by an expansion, and the estimates do not produce a positive example of
$V_Q-V_P$ or settle the general conjecture.

The lower single-family bound uses a reverse isoperimetric theorem for
three-dimensional space forms. The appendix gives a direct proof of the
strict constant bound $\pi(1-\log 2)$ by bounding the volume defect at fixed
inradius, without using that reverse isoperimetric input.

## Scale dependence in a four-ball example

A four-ball expansion in the hyperbolic hyperboloid model has equal common
intersection volumes for every $L>0$ when the thresholds are prescribed as
$\cosh r_i=L a_i$ with fixed $a_i$. If one instead adds a common increment to
the logarithmic radii, the intersection at the initial configuration is
strictly larger than at the expanded configuration for every $L\ge2$.

The example shows that equality of the leading terms at infinity is tied to
the chosen weighted scaling. It concerns that change of scaling and does not
give a sign-reversing expansion at fixed radii.

## Relation to earlier work and scope

The manuscript compares its results with Euclidean large-ball work of
Gorbovickis, with hyperbolic intersection bounds of Bezdek, and with the
plane and higher-dimensional Kneser–Poulsen contributions of Wu and Peng. It
also distinguishes its weighted-radius quantities from relative-volume and
outer-parallel-set formulations in recent hyperbolic geometry literature.

The [six-ball theorem](../hyperbolic-six-balls/README.md) allows arbitrary
radii for at most six balls, or more balls under structural conditions on
preserved distances and positive-volume lens intersections. The results here
allow arbitrary finite ball counts and arbitrary fixed expansions, but only
eventually in the large-ball scale. The two exact comparison ranges are
complementary.

The nine-point construction in
[a separate paper](../hyperbolic-leapfrog/README.md) concerns monotone motions
of point configurations and does not address the Kneser–Poulsen volume
comparisons.

This preprint does not resolve the general Kneser–Poulsen problem in
hyperbolic three-space, and no priority claim beyond the stated literature
comparisons is made.

## Proof and frozen files

The package contains the frozen seventeen-page PDF and its self-contained TeX
source. No verification code or data archive is part of this release; the
paper is analytic. The exact identities are:

- `hyperbolic-large-balls.pdf` — 149942 bytes, SHA-256
  `57DAD6B34D3259EA6F397FD27819AC45DEF540D4F641EB4129F035CB37E24830`.
- `hyperbolic-large-balls.tex` — 53464 bytes, SHA-256
  `8EABF6309B21A18B30D90BB14A383AD91D68014CADE022983E7E70BE375AFBBB`.

The TeX source and PDF were frozen before public release and are unchanged
by DOI backfill.

## Scope and limitations

This is a preprint. It passed project-internal mathematical and artifact
checks within their stated scopes, but external mathematical review and
formal peer review are pending. The large-ball comparisons have
configuration-dependent thresholds, and the bounds on the common
intersection do not establish the general sign conjecture or optimality for
pairs related by an expansion.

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
  large-ball union and intersection comparisons under fixed weighted
  scaling, their equality criterion, and the quantitative intersection
  bounds at arbitrary radii.
