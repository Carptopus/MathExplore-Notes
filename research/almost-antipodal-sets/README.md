# A polynomial gap for approximately antipodal sets and a bound for slightly obtuse angles

Carptopus · v0.2-beta · 27 December 2026

English preprint. Internally audited; external mathematical review and formal
peer review pending.

[Version DOI](https://doi.org/10.5281/zenodo.25690548) · [Concept DOI](https://doi.org/10.5281/zenodo.25690547) ·
[First public package](https://github.com/Carptopus/MathExplore-Notes/tree/c87ebe986bfeeaf6739e13cf0888e18993dc120d/research/almost-antipodal-sets)

[PDF](almost-antipodal-sets.pdf) · [LaTeX source](almost-antipodal-sets.tex) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

## The problem

For a nonempty compact set $X$ in a finite-dimensional real vector space and a
linear functional $f$, set $w_X(f)=\max_X f-\min_X f$. For
$0\le\varepsilon<1$, say that $X$ is *$\varepsilon$-approximately
antipodal* if for every pair of distinct points $x,y\in X$ there is a linear
functional $f$ with
$$
f(y-x)\ge (1-\varepsilon)w_X(f)>0.
$$
The sign of $f$ can be reversed by exchanging the order of the pair. The
condition is invariant under affine isomorphisms and passes to nonempty
compact subsets, since restriction cannot increase the width. At
$\varepsilon=0$ it is the usual antipodal condition: the pair lies on
opposite supporting hyperplanes of $\operatorname{conv} X$. This pairwise
approximation is different from the *almost antipodal* condition of Bezdek
and Lángi, which requires an exactly antipodal pair in each triple.

In a real $d$-dimensional normed space, a finite set whose nonzero distances
all lie in $[1-\varepsilon,1]$ is $\varepsilon$-approximately antipodal.
Conversely, an approximately antipodal set is measured by the norm with unit
ball $K-K$, where $K=\operatorname{conv} X$. The two formulations are
therefore equivalent.

For $d\ge2$, let $E_d$ be the infimum, over all real $d$-dimensional
normed spaces and all sets $X$ of $2^d+1$ distinct points in them, of
$$
1-\frac{\min_{x\ne y\in X}\|x-y\|}{\max_{x\ne y\in X}\|x-y\|}.
$$
Let $E_{d,k}$ be the same infimum when the space must be linearly isometric
to a subspace of $\ell_\infty^{d+k}$. Equivalently, the norm is the maximum
of the absolute values of at most $d+k$ linear functionals.

## Main results

**A universal tolerance for $2^d$ points.** For each integer $d\ge1$, put
$$
J_d=8\lceil\log_2(2d)\rceil,\qquad
e_d=\left(\frac{10^{-6}}{J_d d^3}\right)^2.
$$
Every $e_d$-approximately antipodal finite set in a real
$d$-dimensional space has at most $2^d$ points. In particular, the same
bound holds for sets with all nonzero distances in $[1-e_d,1]$ in any real
$d$-dimensional normed space. In the width formulation, each pair may
choose its own direction, provided the pair crosses at least a $1-e_d$
fraction of the width of the whole set in a direction of positive width.
The vertices of $\{0,1\}^d$ attain the bound in the maximum norm. The
tolerance $e_d$ is not claimed to be optimal.

**The order with few extra coordinates.** For integers $d>4$ and $k\ge1$,
set
$$
n=d+k,\quad A=128\cdot2^k,\quad \tau=(100k(k+1))^{-1},\quad
M=\lceil kA^2/\tau^2\rceil,\quad L_*=100M.
$$
Then
$$
e_d\le E_d\le E_{d,k}\le\frac{4}{\sqrt d+2},
\qquad E_{d,k}\ge\frac{L_*^{-150}}{A\sqrt n}.
$$
The upper bound is witnessed by a set of at least $3\cdot2^{d-1}$ points
in a $d$-dimensional subspace of $\ell_\infty^{d+1}$: retain binary
strings with about equal numbers of zeros and ones, subtract each string's
mean, and append one free bit. For every fixed $k\ge1$ this gives
$E_{d,k}=\Theta_k(d^{-1/2})$; if $1\le k=o(\log d)$, then
$E_{d,k}=d^{-1/2+o(1)}$. The construction uses one suitable normed space,
not every space. Without the restriction on the number of coordinates the
theorem only gives $e_d\le E_d\le4/(\sqrt d+2)$, and the order of $E_d$
is open here.

**An explicit angle window in every Euclidean dimension.** For $d\ge2$ and
$0\le\delta\le1$, let $N_d(\delta)$ be the supremum of the cardinalities
of finite sets $S\subset\mathbb R^d$ such that every angle formed by three
distinct points of $S$ is at most $\arccos(-\delta)$. For every integer
$d\ge2$,
$$
0\le\delta\le(100d)^{-4d-2}\quad\Longrightarrow\quad N_d(\delta)=2^d.
$$
No minimum-distance assumption and no width hypothesis are imposed. The
vertices of $\{0,1\}^d$ attain the cardinality in the Euclidean metric.
Any larger set contains a finite subset of size $2^d+1$, so the same
cardinality conclusion holds without a finiteness assumption on the original
set. The angle theorem forces a strictly larger angle than its endpoint
bound in every configuration of $2^d+1$ points, so the corresponding
infimum is bounded below non-strictly. The explicit angle window is not
claimed to be optimal, and stronger results are already known in dimension
two.

## Proof and scope

The universal bound combines an intersection-packing control of the average
distance of a point from a supporting hyperplane, with directions sampled by
cone measure, a weighted basis, and nearly complete cube edges. Folding the
packing into a cube first recovers a very dense matching to corners; the
edges then reduce the volume deficit enough for a second folding count to
exclude every excess point. For angles, an ellipsoidal axis gap groups nearby
points into clusters whose projected representatives satisfy approximate
antipodality, while every cluster keeps the original angle condition; a
dimension count inside the clusters gives the cardinality bound. For few
extra coordinates, the argument separates a spread-out linear constraint
from a small number of coordinates with large coefficients; the second case
uses a matching lemma allowing a deficit below $2^d$.

These are arguments for arbitrary parameters. The proof does not use computer
search, enumeration tables or external data, and the bibliography is
contained in the LaTeX source. The paper does not claim that either the
universal tolerance $e_d$ or the angle window is optimal, does not determine
the order of $E_d$ without the coordinate restriction, and does not assert
that every normed space realizes the upper-bound construction for $E_{d,k}$.

## Relation to earlier work

The exact cases of antipodal and norm-equilateral sets, including the $2^d$
bound of Danzer and Grünbaum, are classical
([Petty](https://doi.org/10.1090/S0002-9939-1971-0275294-8)). The relative
distance associated with a convex body $K$ has unit ball $(K-K)/2$, and
the equivalence between minimum relative distance $t$ and packing $K$ by
homothets of ratio $t/(2+t)$ is due to Lángi and Lassak
([author's copy](https://www.math.u-szeged.hu/~zlangi/publications/reldist.pdf)).
For $K=\operatorname{conv} X$, the error parameter here corresponds to
$t=2(1-\varepsilon)$ and ratio $(1-\varepsilon)/(2-\varepsilon)$. The
volume bound of Naszódi, Pach and Swanepoel
([arXiv:1608.04639v3](https://arxiv.org/abs/1608.04639v3)) yields the count
$2^d$ only when $\varrho-1$ is of order $2^{-d}/d$ or smaller as $d$
grows. The present theorem improves that scale, not necessarily the numerical
tolerance in every dimension. In the equal-scale, centrally symmetric
translate case of Földvári's arrangements
([arXiv:1806.11069v3](https://arxiv.org/abs/1806.11069v3)), the theorem
applies when $\mu\ge1-2e_d$; arbitrary homothets are not covered. Gerencsér
and Harangi ([arXiv:2612.04183v1](https://arxiv.org/abs/2612.04183v1)) use
near-tilings for exactly antipodal sets whose cardinality is close to $2^d$
from below.

Joós and Lángi
([author's manuscript](https://www.math.u-szeged.hu/~zlangi/publications/seven.pdf))
give $E_2=1-1/\phi$, where $\phi=(1+\sqrt5)/2$. Using Talata's product
result, Naszódi, Pach and Swanepoel construct sets of $3\cdot2^{d-1}$
points with distance ratio less than $2$; the construction here attains the
same cardinality with ratio tending to $1$ as $d\to\infty$. Kobos
([arXiv:1305.6288v2](https://arxiv.org/abs/1305.6288v2)) uses binary strings
and a linear correction to construct exact equilateral sets without
exceeding $2^d$. In small codimension, Frankl
([arXiv:2005.04256v1](https://arxiv.org/abs/2005.04256v1), journal version
[doi:10.1007/s00454-020-00272-2](https://doi.org/10.1007/s00454-020-00272-2))
gives a lower bound on the exact equilateral number of every subspace, using
maximum minors and binary strings. Here the lower bound on $E_{d,k}$
controls the error needed to exceed $2^d$ points.

Erdős and Füredi
([author's copy](https://users.renyi.hu/~p_erdos/1983-30.pdf)) asked for the
best angle forced by $2^d+1$ points. Their conjectured positive angle excess
independent of $d$ was refuted by Kupavskii and Zakharov
([arXiv:1910.00798v3](https://arxiv.org/abs/1910.00798v3)). Kupavskii
([arXiv:1412.4405v2](https://arxiv.org/abs/1412.4405v2)) shows that each fixed
$d$ admits a positive window of exact cardinality $2^d$, using collapsing
clusters and orthogonal dimension reduction. Frankl and Kupavskii
([arXiv:1906.02574v3](https://arxiv.org/abs/1906.02574v3), journal version
[doi:10.1007/s00454-023-00489-x](https://doi.org/10.1007/s00454-023-00489-x))
use long and short distances and near-orthogonality for nearly
$k$-distance sets. The present argument uses clustering in a quantitative
transfer from antipodal width to angles without a distance-band hypothesis.
Lim and McCann
([author's copy](https://www.math.toronto.edu/mccann/papers/LimMcCann20c.pdf))
give cardinality bounds throughout the wider range
$\theta<\arccos(-1/d)$, and their planar result already gives a larger
exact-cardinality window. The paper makes no worldwide-priority claim;
external mathematical review and formal peer review are pending.

## Reproduction and license

Run `tectonic almost-antipodal-sets.tex` in this directory. The bibliography
is included in the source. No programs, enumeration tables or network
services are required. [SHA256SUMS.txt](SHA256SUMS.txt) records the frozen PDF
and LaTeX source; rebuilding in a different environment is not required to be
byte-identical.

The manuscript and documentation are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

OpenAI Codex assisted in deriving arguments, drafting the manuscript and
checking proofs. Carptopus is the sole author and is responsible for the
mathematical claims, proofs and text. Codex is not an author or responsible
author. External mathematical review and formal peer review are pending.

## Version history

- **v0.2-beta (current).** Initial public release: the inverse-polynomial
  tolerance preserving the sharp count $2^d$ in every real normed space,
  the order $\Theta_k(d^{-1/2})$ for $E_{d,k}$ with fixed $k\ge1$, and
  the explicit all-dimension angle window.
