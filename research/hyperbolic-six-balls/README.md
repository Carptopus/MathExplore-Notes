# A Kneser–Poulsen theorem for six balls in hyperbolic three-space

Carptopus · 2027-01-01 · v0.1-beta · English preprint · Internally audited; external review pending

Public preprint v0.1-beta, 1 January 2027:
[Version DOI](https://doi.org/10.5281/zenodo.25862230) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25862229) ·
[Initial public package](https://github.com/Carptopus/MathExplore-Notes/tree/612d780d85d60c263ea0cc4c7b0e4517015e0f0d/research/hyperbolic-six-balls).

[PDF](hyperbolic-six-balls.pdf) · [TeX source](hyperbolic-six-balls.tex) ·
[BibTeX](CITATION.bib)

## The question

Let $P=(P_1,\ldots,P_n)$ and $Q=(Q_1,\ldots,Q_n)$ be labelled configurations
in real hyperbolic three-space $\mathbb H^3$ of curvature $-1$. Write
$P\to Q$ for an expansion in which
$$
\operatorname{dist}(P_i,P_j)\le \operatorname{dist}(Q_i,Q_j)
\qquad(i<j).
$$
For fixed finite radii $r_i\ge0$, place a closed ball of radius $r_i$ at
each $P_i$ and at each $Q_i$, and let $U_P,U_Q$ be the volumes of the union
and $I_P,I_Q$ the volumes of the common intersection.

The Kneser–Poulsen problem asks when an expansion of the centers forces
$U_P\le U_Q$ and $I_P\ge I_Q$. The paper treats these two volume
comparisons in hyperbolic three-space for several finite or local families
of balls. The radii are fixed individually and may differ.

## Main results

**Theorem 1.1.** For every expansion $P\to Q$ in $\mathbb H^3$, the
inequalities
$$
U_P\le U_Q,\qquad I_P\ge I_Q
$$
hold if either $n\le6$, or there is a set of at least $n-4$ labels on which
all pairwise distances are preserved. Centers may coincide at either
endpoint. The second condition bounds the number of exceptional labels, not
the number of growing pairs; for six labels, one preserved distance
suffices.

**Theorem 1.2.** For each growing pair with
$\operatorname{vol}(B_i^P\cap B_j^P)>0$, let
$$
E_{ij}=\{i,j\}\cup
\{k\ne i,j:\operatorname{vol}(B_i^P\cap B_j^P\cap B_k^P)>0\}.
$$
Suppose that every such pair satisfies at least one of the following
conditions:

1. In suitable frames for the two endpoints,
   $\dim\operatorname{span}\{Q_k-P_k:k\in E_{ij}\}\le3$.
2. Within $E_{ij}$, all but at most four labels form a subfamily on which
   all pairwise distances are preserved.
3. There are at most three labels in $E_{ij}\setminus\{i,j\}$.

Then $U_P\le U_Q$ and $I_P\ge I_Q$. The condition and its frames or
subfamily may depend on the pair. For example, the list of third balls is
formed from positive-volume triple intersections, not from the covering
multiplicity at a single point.

The paper also gives a supermodular form of the comparison: under condition
(1) for every required pair, every supermodular function $F$ with
$F(\varnothing)=0$ satisfies
$$
\int_{\mathbb H^3}F(S_P(x))\,dx
\ge \int_{\mathbb H^3}F(S_Q(x))\,dx,
$$
where $S_P(x)=\{i:x\in B_i^P\}$. The two volume comparisons correspond to
particular choices of $F$.

## Proof mechanism

The volume difference is written as a sum of contributions over pairs. Its
auxiliary distribution is independent of the relative frame, so a separate
frame may be chosen for each growing pair. The distribution need not be
positive. On three-dimensional projections it becomes a positive spherical
average, and changes of a Gram matrix in four variable directions are used
to obtain the required signs. A common witness in the initial configuration
first removes irrelevant factors.

For six balls with every distance growing, the proof uses the endpoint
formula to move the final configuration back until a pair is at its initial
distance. The preserved-pair case applies to the first segment, and an
explicit motion compares the last segment. The intermediate configuration
is used for the whole volume comparison rather than splitting individual
terms at separate first contacts.

The appendix gives a strict seven-ball expansion in which a particular
pair contribution is strictly negative after integration and, separately,
in the intersection and negative-union tests. Both global volume
inequalities still hold. The example therefore limits the sign of individual
summands; it does not show that six is the largest number of balls for which
the inequalities can hold.

## Relation to earlier work and scope

The manuscript relates its results to Euclidean bounds of Bezdek and
Connelly, Gorbovickis, and Wu and Peng, and to earlier hyperbolic results of
Belk, Bezdek, Csikós and Horváth, and Wu and Peng. In particular, Belk
treats a continuous expansion of four centers in $\mathbb H^3$ with a
corollary for four unit balls in $\mathbb H^2$ or $\mathbb H^3$; Bezdek's
intersection result uses equal-radius and additional separation, radius and
ball-count restrictions. The present proof works directly with the two
endpoints in dimension three and states its hypotheses explicitly.

The hyperbolic leapfrog construction in
[a separate paper](../hyperbolic-leapfrog/README.md) concerns monotone
motions of point configurations. It does not give a counterexample to a
volume inequality. The two questions are distinct.

This preprint does not establish a general Kneser–Poulsen theorem for
arbitrary numbers of balls in hyperbolic three-space. Its conclusions are
limited to the cases stated above, the seven-ball example only tests the
pairwise sign method, and no priority claim beyond the stated literature
comparisons is made.

## Proof and frozen files

The public manuscript package consists of the frozen thirteen-page PDF and
its self-contained TeX source. No verification code or archive is part of
this release; the result is analytic. The exact identities are:

- `hyperbolic-six-balls.pdf` — 138330 bytes, SHA-256
  `698CF5A473E6AC661C15B869A2DE393D90832B401FC46B1375BD0E34D7742A4E`.
- `hyperbolic-six-balls.tex` — 43009 bytes, SHA-256
  `478B55969C5B58E80E696101410F10E3867FE1A97AE904EFFBB941F6359BCAB8`.

The TeX source and PDF were frozen before public release and are unchanged
by DOI backfill.

## Scope and limitations

This is a preprint. It passed project-internal mathematical and artifact
checks within their stated scopes, but external mathematical review and
formal peer review are pending. In particular, the results do not settle
the unrestricted seven-ball case or the general Kneser–Poulsen problem in
hyperbolic three-space.

## License, use and AI assistance

The public package—including the PDF, TeX source, documentation and
citation information—is licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
It may be shared and adapted for any purpose with appropriate attribution,
a link to the license and an indication of changes; no warranty is given.

OpenAI Codex was used for AI-assisted research and writing, including
mathematical exploration, drafting and checking. OpenAI Codex is not an
author. This preprint has not undergone external peer review.

## Version history

- **v0.1-beta (current).** Initial public release, 1 January 2027.
  Establishes the hyperbolic three-space volume comparisons for at most six
  balls, the four-exception condition, and the pairwise local criterion. An
  appendix exhibits the seven-ball limitation of the individual-summand
  method.
