# Chromatic symmetric reconstruction of trees with two even-degree vertices at distance two

Carptopus · v0.1-beta · 26 December 2026

English preprint. Internally audited; external mathematical review and formal
peer review pending.

Public preprint v0.1-beta, 26 December 2026:
[version DOI](https://doi.org/10.5281/zenodo.25653635) ·
[concept DOI](https://doi.org/10.5281/zenodo.25653634) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/afdd00a349dddf266acff1177f82921286bd3044/research/two-even-tree-csf).

[PDF](two-even-tree-csf.pdf) · [LaTeX source](two-even-tree-csf.tex) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

## Two vertices that the tree singles out

Imagine cutting a tree in every possible way. Each time, record only how many
vertices remain in each piece. Keep the multiplicities, but forget which edges
you cut. For a tree this information is equivalent to its ordinary chromatic
symmetric function. Can you recover the tree from these records alone?

Suppose exactly two vertices have even degree and there is just one vertex
between them. Neither their locations nor their degrees are supplied. A cut
of a single edge gives two even-sized pieces exactly when the edge separates
the two even-degree vertices. This identifies the length of their path in the
data. Cutting both path edges gives two end pieces and a middle piece, called
stations in the paper.

**If neither path edge cuts the tree into equal halves, the answer is yes.**
The records distinguish the tree from every other tree, with no bound on how
many vertices can branch.

For example, start with a three-vertex path. Add one leaf to its left end and
three leaves to its right end. Join its middle vertex to the center of a
separate star with six leaves. Only the two ends of the original path have
even degree (two and four). Cutting the two path edges separately gives sizes
$2+12$ and $4+10$. Cutting the edge to the star gives $7+7$. The theorem
applies: it matters **which** edge bisects the tree.

## Why detecting the path is not enough

The cuts reveal the sizes of the three stations, but a size does not identify
a rooted tree. The proof compares two possible reconstructions. In the
difficult case without an equal split, any discrepancy would force each middle
station to have one very large branch. Rather than trying to reconstruct
either large branch in isolation, the proof eliminates both from a polynomial
comparison. The remaining difference is divisible by a polynomial of strictly
higher degree, so it must vanish.

## What happens at an equal split?

Write $p\le q$ for the end sizes and $m$ for the middle size. A path edge
bisects the tree precisely when $q=p+m$. In that case the theorem still
applies if, in the larger end, all but at most one branch at its path vertex
are single leaves. The exceptional branch may have arbitrary depth.
Reconstruction also holds whenever either even-degree vertex has degree two.

Even beyond the reconstruction criteria, if $p<q$ the data give three separate
tables. For each station and each size, they count how many edges inside that
station cut off that many vertices away from its root. A table does not say
which of those pieces contain others. The general equal-split case with
several nontrivial branches remains open in this paper.

The paper also treats arbitrary distances when each internal vertex of the
path has just one neighbor outside the path, a leaf. It does not resolve
Stanley's conjecture for all trees.

## Related work

The [three-branch-vertex](https://doi.org/10.5281/zenodo.22813491) and
[four-branch-vertex](https://doi.org/10.5281/zenodo.25411511) theorems count
vertices of degree at least three, not vertices of even degree. The
[star-cut](https://doi.org/10.5281/zenodo.25490356) and
[station-path](https://github.com/Carptopus/MathExplore-Notes/tree/838e9c3957ede6c339d0380ec7a044509bd88504/research/station-paths-tree-csf)
criteria have size restrictions not imposed here. The
[visible-core](https://github.com/Carptopus/MathExplore-Notes/tree/838e9c3957ede6c339d0380ec7a044509bd88504/research/visible-cores-tree-csf),
[contraction-sum](https://doi.org/10.5281/zenodo.25497225) and
[unequal-branch](https://doi.org/10.5281/zenodo.25497458) papers give different
reconstruction mechanisms. The present paper neither assumes their hypotheses
nor supersedes them.

This first version combines the end-separation method, the station counts and
the distance-two reconstruction theorems in one proof. The arguments are
mathematical; no computation is required to verify the results.

## Reproduction

Run `tectonic two-even-tree-csf.tex` in this directory. The bibliography is
included in the source. [Checksums](SHA256SUMS.txt) cover the PDF and LaTeX
source.

## License

The manuscript and documentation are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
