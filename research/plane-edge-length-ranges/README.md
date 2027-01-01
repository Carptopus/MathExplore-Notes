# Length ranges of edge-coloured graphs in the plane

Carptopus · 2027-01-01 · v0.1-beta · English preprint · Internally audited; external review pending

Public preprint v0.1-beta, 1 January 2027:
[Version DOI](https://doi.org/10.5281/zenodo.25867887) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25867886) ·
[Public package](https://github.com/Carptopus/MathExplore-Notes/tree/e712ed62f8603c2abcb8b065f7030eb5fcdc493f/research/plane-edge-length-ranges).

[PDF](plane-edge-length-ranges.pdf) · [TeX source](plane-edge-length-ranges.tex) ·
[BibTeX](CITATION.bib)

## The question

Fix finitely many colours and assign a positive length to each. For a finite
edge-coloured graph, consider the length tuples for which the vertices can be
placed at distinct points of the plane with every edge at the length of its
colour. Crossings are allowed, nonedges are unrestricted, and different
colours may have the same length.

## Main results

**Theorem 1.1 (Rational semialgebraic classification).** The possible ranges
of length tuples are exactly the subsets of the positive orthant that are
invariant under common positive scaling and semialgebraic over the rationals.
Equivalently, after fixing one length to be $1$, every rationally defined
semialgebraic set of positive real tuples is the range of a single finite
edge-coloured graph. This holds for every fixed finite palette.

The construction uses equal chords to multiply squared length ratios. A
chain of grids with different colours then implements disjunction without
any bound on the ratios between the prescribed lengths. In the two-colour
case, the feasible ranges are exactly finite unions of intervals and isolated
points; every finite positive endpoint and every positive isolated point is a
real algebraic number. The classification holds with no positive lower
bound and no finite upper bound on the length ratio.

For three colours of lengths $1,x,y$, one graph can impose exactly
$xy=1$ and $x\ne y$. Thus $(2,1/2)$ and $(1/2,2)$ are feasible, while $(2,2)$
fails the product condition and $(1,1)$ is excluded by the second condition.
Separate descriptions of the possible values of $x$ and $y$ cannot express
this coupling.

## Why arbitrary length ratios do not obstruct the construction

The proof represents a binary choice by two nonzero vectors being equal or
opposite. To transfer such a choice between colours, it uses one grid for
each colour and connects the grids in advance. The vector can be chosen
shorter than the shortest edge, so every grid can reproduce it. When the
input lengths change, only the placements of the grids change; the graph,
its colours, and its edge count stay fixed. The longest colour can carry the
vector a long distance while the other grids transfer it only near the two
ends.

## Two-colour ranges and boundary conventions

Let one colour have length $1$ and the other length $d>0$. The feasible set
of $d$ is a finite union of intervals and isolated points with finite
positive endpoints, all real algebraic. It may approach $0$, be unbounded,
or contain gaps. If one also tests $d=0$, the construction accepts zero only
when the graph has no edge of the second colour and its remaining graph is
realizable. When that test is imposed, the full nonnegative feasible range
can be described at once.

## Relation to earlier work and scope

[Ágoston's preprint](https://arxiv.org/abs/2601.07828) gives the two-colour
classification under a positive lower bound and a finite upper bound. The
present paper removes both bounds. Its finite-palette theorem concerns the
plane when vertices must be distinct but edges may cross and nonedges are
unrestricted. It does not classify variants in which vertices coincide,
edge colours are unspecified, or the ambient dimension is higher.

The paper answers the positive-axis version of Problem 40 and the planar
part of Problem 43 for a fixed finite palette as stated in the source
comparison. It makes no claim of global priority beyond those stated
comparisons.

## Proof and frozen files

The package contains the frozen eight-page PDF and its self-contained TeX
source. The paper is analytic; no verification code or data archive is part
of this release. The exact identities are:

- `plane-edge-length-ranges.pdf` — 90543 bytes, SHA-256
  `6D52F066BCD0ADE2699BCF695EC4F85ACB07E89AEB2FFD6B2A0E09F095DBCB8A`.
- `plane-edge-length-ranges.tex` — 27614 bytes, SHA-256
  `58386C69832192A3294311D6A652DA3E3A3CD81D412CAA75E56EC83278599EBD`.

The TeX source and PDF were frozen before public release and are unchanged
by DOI backfill.

## Scope and limitations

This is a preprint. It passed project-internal mathematical and artifact
checks within their stated scopes, including separate proof and manuscript
checks, but external mathematical review and formal peer review are pending.
The range classification concerns one fixed finite palette and a single
graph for each permitted range. It does not assert a uniform graph over all
length tuples, a classification of higher-dimensional realizations, or a
classification when coincident vertices or unspecified edge colours are
allowed.

## License, use and AI assistance

The public package—including the PDF, TeX source, documentation and citation
information—is licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
It may be shared and adapted for any purpose with appropriate attribution, a
link to the license and an indication of changes; no warranty is given.

OpenAI Codex was used for AI-assisted research, proof development, checking
and writing. This preprint has not undergone external peer review.

## Version history

- **v0.1-beta (current).** Public preprint, 1 January 2027. Establishes the
  rational semialgebraic classification of positive length ranges for any
  fixed finite palette, including the unbounded two-colour case.
