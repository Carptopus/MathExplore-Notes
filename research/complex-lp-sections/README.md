# Maximizing complex hyperplane sections of complex ℓp balls

Carptopus · v0.1-beta · English preprint · Internally audited; external review pending

**Later work.** [A unique transition and two-sided stability for complex hyperplane sections of ℓp balls](../complex-lp-switch/README.md) uses this classification to prove the unique transverse transition and two-sided deficit estimates; it does not revise this paper.

Public preprint v0.1-beta, 30 December 2026:
[Version DOI](https://doi.org/10.5281/zenodo.25777144) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25777143) ·
[First public package](https://github.com/Carptopus/MathExplore-Notes/tree/7c7e218763f35653d26aabde410c9d84bda61f57/research/complex-lp-sections).

[PDF](complex-lp-sections.pdf) · [Complete LaTeX and verification archive](complex-lp-sections-source.zip) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt)

## The question

For a complex dimension $n\ge3$ and a finite exponent $p>2$, let
$$
K_{n,p}=\left\{z\in\mathbb C^n:\sum_{j=1}^n |z_j|^p\le 1\right\}.
$$
A complex hyperplane has real codimension two. For a Euclidean unit normal
$a$, let $H_a$ be its orthogonal complex hyperplane and normalize the central
section volume by the volume of $K_{n-1,p}$. Coordinate phases do not affect
this ratio, so it is a function of the squared moduli $x_j=|a_j|^2$, which
lie in the probability simplex.

There are two distinguished candidates: two equal nonzero coordinates, with
weight vector $u_2=(1/2,1/2,0,\ldots,0)$, and all coordinates equal, with
$u_n=(1/n,\ldots,1/n)$. Write their normalized section volumes as
$B=2^{1-2/p}$ and $D_n$. The question is whether any other direction can
give a larger central section.

## Main result

For every $n\ge3$ and every finite $p>2$,
$$
\max_x F(x)=\max\{B,D_n\}.
$$
The complete list of maximizing weight vectors is $\{u_2\}$ when $B>D_n$,
$\{u_n\}$ when $D_n>B$, and $\{u_2,u_n\}$ when $B=D_n$.

Equivalently, up to coordinate permutations and independent phases, a normal
can maximize the central section only when it has two nonzero coordinates of
equal modulus or when all $n$ coordinates have equal modulus. The larger of
the two displayed volumes gives the maximum; at a tie, both families and no
others attain it.

For $n=3$, let $p_3$ be the crossover. It is unique and lies in $(13/2,7)$:
$D_3>B$ for $p<p_3$, $B>D_3$ for $p>p_3$, and the crossing is transverse.
The analogous number of crossovers is not determined here for $n\ge4$.

## Relation to earlier work

The polydisc case $p=\infty$ is different and was already understood:
Oleszkiewicz and Pełczyński proved that the two-coordinate direction is
maximal, and Glover, Tkocz and Wyczesany proved a stability result.

For finite $p>2$, several ranges were already known.
[Jakimiuk and König](https://doi.org/10.4064/sm240526-12-3) proved that
$D_n>B$ for all sufficiently large $n$ and that $B$ is maximal when
$p>10^{56}$ and $n<p/1520$.
[Eriksson's threshold preprint](https://airr.science/papers/ARR-2026-6N2DSEDWGY9VVV5D/versions/v1/)
proves a two-coordinate bound for $p\ge20$ and
$n\le\max\{6,\lfloor p/(6\log2)\rfloor\}$, together with a bound in
arbitrary dimension for the same exponents when the largest weight is at
least $2/5$. [Eriksson's sharp-bound preprint](https://airr.science/papers/ARR-2026-2HKCEAS2KY9TARR9/versions/v1/)
gives a dimension-free sharp bound approached along the diagonals; its upper
bound at that limit does not by itself select a maximizer at a fixed finite
$n$.

Thus concentrated high-$p$ regions with bounded dimension, large dimensions
at fixed $p$, and the polydisc case overlap prior work and are not presented
as new here. The present proof does not rely on the numerical verifications
in either Eriksson preprint. The comparisons are not claims of priority.

## Proof and verification

The proof compares the relevant Fourier integrals at the actual
finite-dimensional diagonal. It retains the signs of odd powers and bounds
the two largest factors at a common frequency. A stationarity argument
restricts the largest weight of a maximizing normal. Rotations reduce the
three- and four-dimensional cases; signed averages, joint tails,
concentrated tails and a common-frequency bound treat the remaining
dimensions.

The accompanying source archive is the complete frozen package. It contains
eight TeX files, six Python verification programs, their README, the frozen
source manifest and `BUILD.md`. Its 17 entries and the public PDF have these
identities:

- `complex-lp-sections.pdf` — 398021 bytes, SHA-256
  `9DE493DD72FCD6DADDB87F2516B70B2D47A90897BEF0832036095037F3F0A3DD`.
- `complex-lp-sections-source.zip` — 87348 bytes, SHA-256
  `7C168EFD238ABF27E2ECD25942CF0868A9C297E6353F68E14EF2DF0043A18BC1`.

Extract the archive and use Python 3 with assertions enabled and only the
standard library; the reference environment is CPython 3.13.11. From the
extracted directory, run the six commands in `verification/README.md` one at
a time:

```text
python -B verification/angular.py
python -B verification/crossover.py
python -B verification/endpoint_gaps.py
python -B verification/two_pairs.py
python -B verification/aq_joint_tail.py
python -B verification/at_delayed_tail.py
```

Each must exit with status zero and pass its assertions. `BUILD.md` records
reference outputs and compiler information. The scripts test the finite
angular, crossover, endpoint, two-pair, joint-tail and delayed-tail
certificates using integer and rational arithmetic. They do not replace the
analytic reductions, scalar estimates or coverage arguments in the paper.
Finite checks support the written proof rather than standing in for it.

## Scope and limitations

This is a preprint. It passed project-internal mathematical and artifact
checks, but external mathematical review and formal peer review are pending.
The theorem concerns complex hyperplanes, of real codimension two, and not
real hyperplanes. It treats finite $p>2$ and $n\ge3$; it does not extend the
new comparison to $p=\infty$. For $n\ge4$, the paper determines the maximum
by comparing $B$ and $D_n$ but does not determine how many times or where the
sign of $D_n-B$ changes as $p$ varies. The unique-crossover assertion is only
for $n=3$. No worldwide-priority claim is made.

## License, use and AI assistance

The public package—including the PDF, complete LaTeX and verification
archive, documentation, citation information and checksum manifest—is
licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
It may be shared and adapted for any purpose with appropriate attribution,
a link to the license and an indication of changes; no warranty is given.

OpenAI Codex was used for AI-assisted mathematical research, computation,
drafting and checking. Carptopus is the sole author and is responsible for
the claims, proofs, text and final manuscript. Codex is not an author or a
responsible author.

## Version history

- **v0.1-beta (current).** Initial public release, 30 December 2026. Gives
  the full finite-$p$ classification for $n\ge3$, the unique transverse
  crossover for $n=3$, and the complete LaTeX source and six verification
  programs.
