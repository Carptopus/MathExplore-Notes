# A unique transition and two-sided stability for complex hyperplane sections of ℓp balls

Carptopus · v0.1-beta · English preprint · Internally audited; external review pending

Public preprint v0.1-beta, 30 December 2026:
[Version DOI](https://doi.org/10.5281/zenodo.25780560) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25780559) ·
[First public package](https://github.com/Carptopus/MathExplore-Notes/tree/644ba952434783efa0128ed68fe39e706bfa389f/research/complex-lp-switch).

[PDF](complex-lp-switch.pdf) · [TeX source](complex-lp-switch.tex) ·
[BibTeX](CITATION.bib)

## The question

For a complex dimension $n\ge3$ and a finite exponent $2<p<\infty$, let
$$
K_{n,p}=\left\{z\in\mathbb C^n:\sum_{j=1}^n |z_j|^p\le1\right\}.
$$
A complex hyperplane has real codimension two. For a Euclidean unit normal
$a$, write
$$
F_p(x)=\frac{\operatorname{vol}_{2n-2}(K_{n,p}\cap a^\perp)}
{\operatorname{vol}_{2n-2}(K_{n-1,p})},\qquad x_j=|a_j|^2.
$$
Independent phases do not change this ratio. Let
$e^{(2)}=(1/\sqrt2,1/\sqrt2,0,\ldots,0)$,
$e^{(n)}=(1/\sqrt n,\ldots,1/\sqrt n)$, and
$$
D_n(p)=F_p(e^{(n)}),\qquad B(p)=F_p(e^{(2)})=2^{1-2/p},\qquad
M=\max\{D_n(p),B(p)\}.
$$
The [earlier preprint](https://doi.org/10.5281/zenodo.25777144) classifies
all maximizers of $F_p$: the maximum is $M$, attained only by the diagonal
and/or two-coordinate families that realize it, up to phases and
permutations. The present paper uses that classification as an input and
studies how the maximizing direction changes with $p$ and how the deficit
$M-F_p(x)$ is quantitatively controlled.

## Main results

For every $n\ge3$, there is exactly one finite exponent $p_n>6$ at which
$D_n(p_n)=B(p_n)$. The crossing is transverse:
$$
D_n>B\quad(2<p<p_n),\qquad D_n<B\quad(p>p_n),\qquad
(D_n-B)'(p_n)<0.
$$
The thresholds increase strictly with dimension. Thus, as $p$ runs from
$2$ to infinity, the maximizing normal switches uniquely from the diagonal
direction to a two-coordinate direction, with both families and no others
maximizing at the transition. Uniqueness and transversality for $n=3$ were
already proved in the earlier preprint; the new range of the transition
assertion is $n\ge4$.

For every $n\ge3$, every finite $p>2$, and every unit normal $a$, set
$u=1/p$, $u_n=1/p_n$, $\theta=1-2/p$, $x_j=|a_j|^2$,
$$
V=\sum_{j=1}^n\left(x_j-\frac1n\right)^2,\qquad
r=\|a-e^{(2)}\|_2,\qquad W=\min\{r,pr^2\}.
$$
With $v_+=\max\{v,0\}$, the paper proves
$$
M-F_p(x)\asymp
\theta\min\left\{V+(u_n-u)_+,\;W+(u-u_n)_+\right\}.
$$
Here $\asymp$ means upper and lower bounds by positive absolute constants,
independent of $n$, $p$ and the direction. The estimate includes the tie
$p=p_n$, the degeneracy as $p\downarrow2$, and the change from quadratic
to linear loss near the two-coordinate direction as $p$ grows. The
constants are not optimized.

## Relation to earlier work

The first input is Carptopus, *Maximizing complex hyperplane sections of
complex ℓp balls*, v0.1-beta, [doi:10.5281/zenodo.25777144](https://doi.org/10.5281/zenodo.25777144).
Besides the classification used throughout the present paper, it already
contains the three-dimensional unique transverse transition and the strict
ordering of diagonal volumes that starts the earlier dimension-three
argument. The present paper supplies a short independent comparison in
dimension three, proves the missing higher-dimensional uniqueness and
transversality, and establishes the two-sided deficit estimate. It does not
replace the earlier classification or its verification package.

Within finite $p>2$, earlier work also established important portions of
the picture. [Jakimiuk and König](https://doi.org/10.4064/sm240526-12-3)
proved that the diagonal wins for fixed finite $p$ and sufficiently large
$n$, as well as two-coordinate maximality in a large-$p$ range.
[Eriksson's threshold preprint](https://airr.science/papers/ARR-2026-6N2DSEDWGY9VVV5D/versions/v1/)
gives a crossing in every dimension and the large-$n$ asymptotic
$p\sim6n\log2$ for choices of crossings in $[3,\infty)$.
[Eriksson's sharp-bound preprint](https://airr.science/papers/ARR-2026-2HKCEAS2KY9TARR9/versions/v1/)
proves a dimension-free sharp upper bound along the diagonal limit. Its
bound at that limit does not by itself select a maximizer at a fixed finite
$n$. These overlapping ranges are prior work and are not claimed here.

The polydisc case $p=\infty$ is different and was already understood:
Oleszkiewicz and Pełczyński proved the two-coordinate maximum, and Glover,
Tkocz and Wyczesany proved a one-sided stability estimate. The present
paper concerns finite $p>2$, uses the actual finite-dimensional maximum
$M$, and proves two-sided bounds over the whole simplex, including both
sides of the transition. Comparisons with earlier work are not claims of
priority.

## Proof and frozen files

The proof starts from convexity of the density of a sum of at least two
independent copies of a suitable planar random variable in the squared
radius. Convolution and a strictly positive derivative of the normalized
diagonal volume locate the transition. The stability estimate first treats
small maximum weight in large dimensions, then normals with a large weight
and both exponent endpoints, and finally uses nondegeneracy at the two
candidate directions together with compactness for the remaining finitely
many dimensions.

The public manuscript package consists of the frozen 15-page PDF and its
self-contained TeX source. No separate verification archive is part of this
release. Their exact identities are:

- `complex-lp-switch.pdf` — 157789 bytes, SHA-256
  `9C1EDC5601FAD5AF53DDFE981DE99FC9C594085EB5688A1972F2C256D20875A9`.
- `complex-lp-switch.tex` — 48561 bytes, SHA-256
  `9922CA6A103261D0C014D07E0659A05E1F9AEEFCACC94A6D5961C0DF33AD2A1F`.

The TeX file is self-contained and was compiled with Tectonic 0.17.0. The
PDF and source were frozen before release and are not changed by DOI
backfill.

## Scope and limitations

This is a preprint. It passed project-internal mathematical and artifact
checks, but external mathematical review and formal peer review are
pending. The results concern complex hyperplanes, of real codimension two,
and finite $p>2$; they do not treat real hyperplanes or $p=\infty$. The
paper proves uniqueness and strict ordering of the transitions but does not
give a closed formula for $p_n$ and does not optimize the constants in the
stability estimate. No worldwide-priority claim is made.

## License, use and AI assistance

The public package—including the PDF, TeX source, documentation and
citation information—is licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
It may be shared and adapted for any purpose with appropriate attribution,
a link to the license and an indication of changes; no warranty is given.

OpenAI Codex was used for AI-assisted mathematical research, computation,
drafting and checking. Carptopus is the sole author and is responsible for
the claims, proofs, text and final manuscript. Codex is not an author or a
responsible author.

## Version history

- **v0.1-beta (current).** Initial public release, 30 December 2026. Proves
  the unique transverse transition in every complex dimension (new for
  $n\ge4$) and the two-sided deficit estimate over all dimensions, finite
  $p>2$ and all directions.
