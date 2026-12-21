# Chromatic symmetric reconstruction from star cuts and tied largest branches

Carptopus · v0.1-beta · 21 December 2026

English preprint. Internally audited; external mathematical review and formal
peer review pending.

Public preprint v0.1-beta, 21 December 2026:
[version DOI](https://doi.org/10.5281/zenodo.25490356) ·
[concept DOI](https://doi.org/10.5281/zenodo.25490355) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/05b9b41bc6c32ebbe84a761bc1701755456f11ce/research/star-cuts-tree-csf).

[PDF](star-cuts-tree-csf.pdf) · [LaTeX source](star-cuts-tree-csf.tex) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

## What do the cuts tell us?

Cut any subset of the edges of a tree and write down the sizes of the pieces,
without their names or positions. For each list of sizes, count how many cuts
produce it. For trees this table carries the same information as the ordinary
chromatic symmetric function. The question is whether another tree could give
exactly the same table.

**A star of large cuts.** Choose a positive integer threshold. Cut every edge
that separates two sides both larger than the threshold. If every remaining
piece is still larger than the threshold and shrinking each piece to a point
gives a star with at least two edges, the table identifies the original tree
among all finite trees. Only the pattern of connections between the pieces has
to be a star. The pieces themselves may branch arbitrarily often.

**Tied largest branches.** Suppose deleting a vertex leaves exactly $m\ge 2$
branches of maximum size $v$. Write $c=n-mv$ for the number of vertices left
after setting those branches aside, including the deleted vertex. The two main
theorems together give the sufficient condition

$$c\ge v-m,\qquad\text{equivalently}\qquad n\ge (m+1)v-m.$$

For instance, take two largest branches of ten vertices each. The star argument
at threshold nine applies when the centre has at least ten vertices. The second
argument also works with eight or nine, so **28 vertices suffice instead of
30**. With paths of lengths 10, 10 and 7 attached to one vertex, the centre has
eight vertices. Threshold nine leaves it too small; any positive threshold below
nine cuts consecutive edges on a long path and leaves a singleton. Higher
thresholds cut nothing. The second theorem applies even though no threshold
gives the required star. This small example illustrates the difference between
the hypotheses, not a claim of priority at order 28.

These are sufficient conditions. The paper also gives tests for some trees
outside the bound. When the centre is a single vertex, for example, it can be
enough to recover three noncollinear records of cuts within the branches, even
when none of those records determines an individual branch. Neither arbitrary
tied branches nor Stanley's question for all trees is settled here.

## Relation to the earlier papers

The [three-branch-vertex](https://doi.org/10.5281/zenodo.22813491) and
[four-branch-vertex](https://doi.org/10.5281/zenodo.25411511) papers count
vertices of degree at least three. Here the hypotheses concern the sizes and
arrangement of pieces after cutting edges. The number of branch vertices is not
bounded.

[Atwell VII](https://doi.org/10.5281/zenodo.25292693) already covers $2m\ge v$.
[Xu's announcement](https://doi.org/10.5281/zenodo.25142195) claims the case
$m\ge13$; the proofs here do not rely on that claim. The range $2\le m\le12$ and
$v>2m$ avoids those two overlaps but can still meet other known criteria.
Section 12 gives the detailed comparison.

For the star argument see Sections 3–6. Sections 7–8 handle the smaller centre.
Sections 9–10 recover joint cut data for individual branches and use them to
distinguish additional trees. Section 11 illustrates why the hypotheses and the
information recovered in these arguments differ.

## Reproduction

The proofs do not depend on a computer search. Run
`tectonic star-cuts-tree-csf.tex` in this directory to build the paper. The
bibliography is included in the source.

## Authorship and license

OpenAI Codex assisted with research, proof development, checking, and
manuscript preparation. Carptopus is the sole author and assumes responsibility
for the mathematical claims and final text. The manuscript and documentation
are licensed under [CC BY 4.0](LICENSE.md).
