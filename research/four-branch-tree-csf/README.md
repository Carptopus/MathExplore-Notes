# Trees with four branch vertices are determined by their chromatic symmetric functions

Carptopus · v0.1-beta · 19 December 2026

English preprint. Internally audited; external mathematical review and formal
peer review pending.

Public preprint v0.1-beta, 19 December 2026:
[version DOI](https://doi.org/10.5281/zenodo.25411511) ·
[concept DOI](https://doi.org/10.5281/zenodo.25411510) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/008f3b7212521ef001f45c15fa074c5d2a32b708/research/four-branch-tree-csf).

[PDF](four-branch-tree-csf.pdf) · [LaTeX source](four-branch-tree-csf.tex) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

## What changes at four branch vertices?

A branch vertex has degree at least three. With three such vertices, the paths
joining them form a single chain. With four, one vertex can also lie at the
junction of the paths to the other three. The proof must distinguish the two
arrangements even when the degrees and lengths give no labels to the vertices.

The main theorem identifies a tree with exactly four branch vertices among all
finite simple graphs using its ordinary chromatic symmetric function. Arm
lengths and distances between successive branch vertices may repeat. The
degrees have no upper bound. The earlier
[three-branch paper](https://doi.org/10.5281/zenodo.22813491) supplies the
cases with at most three branch vertices. Together the two results identify
all trees with at most four branch vertices and, in particular, all trees
with at most six leaves.

## A ten-vertex example

Start with a path or a star on four vertices. Attach leaves to each vertex
until all four have degree three. Both trees have six leaves, six arms of
length one and three edges between branch vertices. These data alone cannot
tell the trees apart.

Cut one edge and record the sizes of the two pieces.

| Sizes | Path arrangement | Star arrangement |
| --- | ---: | ---: |
| 1 and 9 | 6 | 6 |
| 3 and 7 | 2 | 3 |
| 5 and 5 | 1 | 0 |

Only the middle edge of the path splits the tree in half. In the power-sum
expansion of the chromatic symmetric function, the coefficient of `p₅²`
counts exactly these balanced cuts here. Each cut contributes once, with sign
`(−1)⁸ = 1`. With arbitrary lengths, different cuts can contribute to the same
coefficient. The proof combines several kinds of counts to resolve such
coincidences.

## How to read the proof

1. Section 2 derives the data used in every comparison. The two-state sum
   records how the arm lengths and distances enter the generalized degree
   polynomial. Two tables count what happens when cuts move along a path.
   Marking a large component then recovers information about the smaller
   pieces cut away.
2. Sections 3 and 4 compare two paths and two stars, respectively. Here
   “path” and “star” describe how the four branch vertices are connected after
   suppressing intermediate degree-two vertices.
3. Section 5 rules out equality between a path arrangement and a star
   arrangement. This is the additional comparison needed beyond three branch
   vertices.

A tree with seven leaves can already have five branch vertices. The proof
gives no classification of that full layer or of trees with more branch
vertices. Stanley's question for arbitrary trees is outside the scope of this
paper.

## Reproduction

The proof is deductive, and there is no computational supplement. Building the
paper requires a standard LaTeX distribution with AMS packages, geometry,
mathtools, booktabs and hyperref. Run `tectonic four-branch-tree-csf.tex` in
this directory to rebuild the PDF.

## Authorship and license

OpenAI Codex assisted with research, proof development, checking, and
manuscript preparation. Carptopus is the sole author and assumes
responsibility for the mathematical claims and final text. The manuscript and
documentation are licensed under [CC BY 4.0](LICENSE.md).
