# Planar lattice width with three or four interior lattice points

Carptopus · v0.1-beta · 27 December 2026

English preprint. Internally audited; external mathematical review and formal
peer review pending.

Public preprint v0.1-beta, 27 December 2026:
[version DOI](https://doi.org/10.5281/zenodo.25680558) ·
[concept DOI](https://doi.org/10.5281/zenodo.25680557) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/60f3f2f5784a8e91d5da06dae9f8378d7ea33853/research/planar-width-three-and-four).

[PDF](planar-width-three-and-four.pdf) · [LaTeX source](planar-width-three-and-four.tex) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

## The problem

Put a compact convex body \(K\subset\mathbb R^2\) with nonempty interior on
the integer lattice. For a nonzero integer linear form
\(\lambda(x,y)=px+qy\), set
\(w_\lambda(K)=\max_K\lambda-\min_K\lambda\). The lattice width is the
minimum over all nonzero \(\lambda\in\mathbb Z^2\),
\[
w(K)=\min_{\lambda\in\mathbb Z^2\setminus\{0\}} w_\lambda(K).
\]
Write \(i(K)\) for the number of interior lattice points of \(K\); boundary
lattice points are not counted. For \(k\ge0\), the planar flatness constant
is
\[
\mathrm{Flt}(2,k)=\sup\{w(K): i(K)\le k\}.
\]
The bodies may have curved boundary; neither polygonal nor rational
vertices are assumed. Up to an integer affine unimodular map (linear part
in \(\mathrm{GL}_2(\mathbb Z)\), translation in \(\mathbb Z^2\)), both
\(w(K)\) and \(i(K)\) are invariant.

## Main results

**Width with at most three or four interior lattice points.** If
\(i(K)\le4\), then \(w(K)\le4\), and the value \(4\) is attained by bodies
with exactly four interior lattice points. If \(i(K)\le3\), then
\(w(K)=4\) if and only if \(K\) is integer affine unimodularly equivalent
to one of
\[
4\Delta_2,\qquad T=\tfrac13\conv\{(-5,1),(7,-5),(1,7)\},
\]
where \(\Delta_2=\conv\{(0,0),(1,0),(0,1)\}\). Both representatives have
exactly three interior lattice points, and they are the only equality
classes with at most three interior lattice points. In particular,
\[
\mathrm{Flt}(2,3)=\mathrm{Flt}(2,4)=4.
\]
The bound for four interior lattice points is attained, for example, by
\[
K_4=2\conv\{(1,0),(0,1),(-1,-1)\},
\]
which has exactly four interior lattice points and width \(4\).

**The gap above width \(4\).** For every \(4<s\le14/3\), the minimum of
\(i(K)\) over planar convex bodies with \(w(K)\ge s\) is five, and the same
minimum is attained with \(w(K)=s\). At the upper end,
\[
U=\conv\{(-2,0),(8/3,-7/3),(1/3,7/3)\}
\]
has width \(14/3\) and exactly five interior lattice points; scaling \(U\)
about an interior point by the factor \(3s/14\) gives bodies of width
exactly \(s\) and exactly five interior lattice points for every
\(4<s\le14/3\).

## Proof and scope

The necessity argument combines the integer gaps occupied by sections of
the body on exterior lattice lines with separating lines through excluded
lattice points. With at most three interior points, the case analysis
forces the two equality classes. With four noncollinear interior points,
the interior lattice polygon has three possible convex hulls: a triangle
containing the fourth point, a triangle with one point on an edge (three
collinear points and a fourth off the line), or a unit square. In the
square case the proof splits according to whether one point crosses two
adjacent exterior lines. These are arguments for arbitrary parameters:
the upper bounds and the three-point equality classification do not use
computer search, enumeration tables or external data. Bounds already
available for lattice polygons do not cover arbitrary real convex bodies,
and area bounds do not exclude widths just greater than \(4\).

The paper does **not** classify all equality bodies with four interior
lattice points, does **not** determine \(\mathrm{Flt}(2,5)\) and asserts
no upper bound for five interior lattice points. It gives the lower bound
\(\mathrm{Flt}(2,5)\ge14/3\) through the explicit example \(U\). The
interval statement above is a sharp jump in the minimum number of interior
lattice points just above width \(4\), not a maximum-width theorem at
five points.

## Relation to earlier work

Averkov, Codenotti, Freyer and Huang
([arXiv:2604.27260v2](https://arxiv.org/abs/2604.27260v2)) determine
\(\mathrm{Flt}(2,1)\) and discuss the values and extremizers for \(k=0,2\).
Their Proposition 2.2 with \(d=m=2\) gives the upper bounds
\(2+4/\sqrt3\) and \(6\) for \(k=3\) and \(k=4\), respectively, and their
Proposition 2.21 and (2.8) already relate the suprema for exactly and at
most \(k\) interior points. The collinear case uses the integer version of
the generalized flatness constant of Codenotti, Hall and Hofscheier
([arXiv:2110.02770v1](https://arxiv.org/abs/2110.02770v1)).

For lattice polygons, the width recursion of Castryck and Cools
([arXiv:1106.3762v2](https://arxiv.org/abs/1106.3762v2), Theorem 4)
already gives the bounds in the noncollinear cases here: the interior
polygons in the normalizations have width one or two, and the exceptional
standard-simplex dilates can be checked directly. With three noncollinear
interior points the interior polygon is a unimodular triangle, so in the
lattice-polygon class equality occurs only for \(4\Delta_2\); the
four-point example \(K_4\) is the polygon whose width is computed in the
proof of Theorem 3 of that paper. Bohnert's area bounds
([arXiv:2305.11485v2](https://arxiv.org/abs/2305.11485v2), Theorem 1.2),
combined with the lower bound \(3w(K)^2/8\) for the area, do not exclude
widths just greater than \(4\) for three or four interior points. The
fixed-denominator enumerations of Bohnert and Springer
([arXiv:2410.17244v1](https://arxiv.org/abs/2410.17244v1), Theorem 1.1)
apply to rational polygons rather than arbitrary real convex bodies.

The five-point example \(U\) is explicitly identified with the published
Springer--Bohnert data
([Zenodo record 13960791](https://zenodo.org/records/13960791)), line 1120
of `maximal_i5.txt`; it is not new here. The paper does not claim either
equality shape in the main theorem is new. Within the sources checked for
this manuscript, the increment is the upper bound for arbitrary planar
convex bodies with at most four interior lattice points and the complete
equality classification for at most three interior lattice points,
together with the stated corollary. The paper makes no worldwide-priority
claim; external mathematical review and formal peer review are pending.

## Reproduction and license

Run `tectonic planar-width-three-and-four.tex` in this directory. The
bibliography is included in the source. No programs, enumeration tables or
network services are required. [SHA256SUMS.txt](SHA256SUMS.txt) records the
frozen PDF and LaTeX source; rebuilding in a different environment is not
required to be byte-identical.

The manuscript and documentation are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

OpenAI Codex assisted in deriving arguments, drafting the manuscript and
checking proofs. Carptopus is the sole author and is responsible for the
mathematical claims, proofs and text. Codex is not an author or responsible
author. External mathematical review and formal peer review are pending.

## Version history

- **v0.1-beta (current).** Initial public release: the upper bound for at
  most four interior lattice points, the equality classification for at
  most three, and the width interval \((4,14/3]\).
