# The minimum number of single intersections among quadratically many triples

Carptopus · 2027-01-02 · v0.1-beta · English preprint · Internally audited; external review pending

Public preprint v0.1-beta, 2 January 2027:
[Version DOI](https://doi.org/10.5281/zenodo.25891391) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25891390) ·
[Public package](https://github.com/Carptopus/MathExplore-Notes/tree/ff882a2f3103eced8a19883793d30b522084ee54/research/johnson-single-intersection).

[PDF](johnson-single-intersection.pdf) · [TeX source](johnson-single-intersection.tex) ·
[BibTeX](CITATION.bib)

## The question

Among $\ell$ distinct triples on $n$ points, let $\rho(n,\ell)$ be the
minimum number of unordered pairs of triples that meet in exactly one point.
Equivalently, $\rho(n,\ell)$ is the minimum number of edges induced by
$\ell$ vertices in the generalized Johnson graph $G(n,3,1)$.

## Main results

**Theorem 1.1 (Leading coefficient at quadratic density).** For every fixed
$c>0$, there is an explicit value $f(c)$ such that
\[
  \rho(n,\ell)\sim n^3 f(c)
  \qquad\text{whenever}\qquad
  \ell\sim cn^2.
\]
The value is given by a convergent series obtained by successive
one-variable optimizations. Its error after $a$ stages is at most
$2^{-3a}/8$, uniformly in $c$.

For rational $c\ge0$ and every integer $N\ge32$, a rational approximation to
$f(c)$ with absolute error at most $25/N$ can be computed using
$O(N^3\log^2 N)$ rational arithmetic, comparison and integer-part
operations. This is an arithmetic cost bound in $N$, not a claim about
measured running time or about polynomial time in a requested number of
digits.

The finite-family result is stronger than the stated asymptotic. For every
fixed $C>0$,
\[
  \rho(n,\ell)=n^3 f(\ell/n^2)+O_C(n^{5/2})
\]
uniformly over integers $0\le\ell\le Cn^2$ as $n\to\infty$. The leading
term must use the actual density $\ell/n^2$; the uniform error does not
allow replacing that density by a merely asymptotic value $c$.

The proof first solves a weighted variational problem and then returns to
finite triple systems. A central interval is handled by two geometric
staircases, while successive finite reductions leave a table of at most a
fixed fraction of the preceding one. The resulting approximation and
integer rounding yield the uniform remainder above. A rational grid
evaluates the recursive formula and controls the optimization error.

## Scope and relation to earlier work

The paper determines the leading coefficient at every fixed positive
quadratic density. In the subquadratic regime
$\ell/n\to\infty$ and $\ell/n^2\to0$, the asymptotic
$\ell^2/(2n)$ is already known; the matching estimates used there do not
extend directly to fixed positive $c$. Earlier cyclic constructions and
spectral bounds give upper and lower bounds that agree at positive
half-integers, but leave the coefficient undetermined between them.

This is a study of unordered pairs of triples meeting in exactly one point.
It does not settle the general Erdős–Sós supersaturation problem for other
parameters. Nor does it give an exact formula for every finite $n$,
classify every extremal family, or show that every optimal path in the
evaluation recursion terminates after finitely many steps. The finite
evaluation at any prescribed error does not depend on that last question.

## Proof and frozen files

The package contains the frozen 39-page PDF and all eight self-contained
TeX sources. The paper is deductive; no verification program or data
archive is part of this release. The exact files are:

- `johnson-single-intersection.pdf` — 279241 bytes, SHA-256
  `58650855c564a1e6fdb2771cb0393d4924124a03aa40d4764226f98b0e2a4231`.
- `johnson-single-intersection.tex` — 12840 bytes, SHA-256
  `3dbd871f8f0d9bb163b2cdba75f55948bbd7a6488aaa6c518b126a951ae29122`.
- `flows.tex` — 20810 bytes, SHA-256
  `4aaead3ad5a7c5b067d731f5b7b51844161e335f89bb742edc73cabc750e3ab0`.
- `folding.tex` — 20452 bytes, SHA-256
  `2a8d3c2154c04dd2c684d22a8021e452cff0f8b8e6b938323c8ad3367ed276d0`.
- `stairs.tex` — 10716 bytes, SHA-256
  `0152d3a2dc55c94e06b53d786dfe2261b4c387e5e197eec3e1159c5565522c9f`.
- `peeling.tex` — 14693 bytes, SHA-256
  `ef11aebfd5b804e4b6d6cef17f63ee913aec09cd7483b970bb429e877b2a0ebd`.
- `evaluation.tex` — 11683 bytes, SHA-256
  `33785bd36c4cf0b3c94458ee4da1850449d8529d90c74fd4f88c731959758081`.
- `realization.tex` — 13909 bytes, SHA-256
  `69171b353490c38878747e5c5f62809f30110489270bec8f85c30a8b44e6d862`.
- `central.tex` — 21337 bytes, SHA-256
  `563569d31add668272ee98fd19917f3b2e4fc675918c72901f348a9a05bd3bb0`.

## Building the PDF

Keep all eight `.tex` files in the same directory and compile the main file
`johnson-single-intersection.tex`. From this directory, the tested entry
point is

```text
tectonic johnson-single-intersection.tex
```

Tectonic 0.17.0 produced the deposited PDF without unresolved references or
layout warnings. The TeX source and PDF were frozen before public release
and are unchanged by DOI backfill.

## License, use and AI assistance

The public package—including the PDF, TeX sources, documentation and
citation information—is licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
It may be shared and adapted for any purpose with appropriate attribution, a
link to the license and an indication of changes; no warranty is given.

OpenAI Codex was used for AI-assisted research, proof development, checking,
verification and writing. This preprint has not undergone external peer
review.

## Version history

- **v0.1-beta (current).** Public preprint, 2 January 2027. Determines the
  leading coefficient for one-point intersections among quadratically many
  triples, gives a convergent rational evaluation rule, and proves a uniform
  finite-family error estimate.
