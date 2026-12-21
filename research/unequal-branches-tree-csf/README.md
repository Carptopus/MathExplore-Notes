# Two-cut data and chromatic symmetric reconstruction with unequal large branches

Carptopus · v0.2-beta · 21 December 2026

English preprint. Internally audited; external mathematical review and formal
peer review pending.

Public preprint v0.2-beta, 21 December 2026:
[version DOI](https://doi.org/10.5281/zenodo.25497458) ·
[concept DOI](https://doi.org/10.5281/zenodo.25497456) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/5ea30b27ba7bb4526504a1f3e16cb71b8a0477f4/research/unequal-branches-tree-csf).

[PDF](unequal-branches-tree-csf.pdf) · [LaTeX source](unequal-branches-tree-csf.tex) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

## Two questions about cutting a tree

**What can two cuts reveal?** The data list the sizes of the pieces after cutting one or two edges, including multiplicities, but never identify the edges. Under explicit tests these data determine how often a smaller side of one cut is contained in the smaller side of another. With a unique most balanced edge and unequal sides they also let us assign counts to its two sides. This is an information theorem, not a claim that two cuts reconstruct the tree.

**When does the full cut table identify the tree?** Take three rooted trees of sizes $M,v,c$ and join the root of the smallest to each of the other roots by one edge. Assume

$$c<v<M<v+c.$$

The two larger trees are the arms. In the arm of size $M$, every branch at its root must have size less than $v$. The paper gives several alternative sufficient conditions for the full cut table, equivalently the chromatic symmetric function, to identify the original tree among **all** trees. No proposed decomposition of a competitor is supplied.

For example, let $e$ be the largest size of a branch attached to either arm root, measured inside that arm. When $2e\le M+c$, it suffices that the two arms have different numbers of branches of size $e$. Even if they have the same positive number $l$, the bound $(l+2)e\le M+c$ suffices. These tests allow arbitrarily many branch vertices.

## Why local ambiguity need not persist

The most delicate situation in the paper has one largest internal branch on each arm, both of the same size. Removing those branches leaves two residual rooted trees, giving four rooted trees to compare. The paper uses relations among the four, rather than assuming they can all be recognized in isolation.

For instance, each of the four can have two seven-vertex branches. Put two three-vertex rooted stars inside one of them, or one inside each, filling unused places with leaves. The two arrangements can have identical rooted one- and two-cut data even though they are not isomorphic. In the example family the full tree is nevertheless identified: after removing a local root, the two seven-vertex branches cannot accommodate three disjoint connected sets of five vertices. The proof explains the additional coefficient conditions under which this obstruction works.

The family illustrates a difference between sufficient tests. It is not a counterexample to reconstruction, and the paper does not cover all unequal arms or settle Stanley's general question.

## Scope and version

The [three-branch-vertex](https://doi.org/10.5281/zenodo.22813491) and [four-branch-vertex](https://doi.org/10.5281/zenodo.25411511) papers classify by the number of vertices of degree at least three. The [star-cut and tied-branch paper](https://doi.org/10.5281/zenodo.25490356) imposes other conditions on the placement of large cuts and on ties at the center. Ties *within* two arms of different orders are a separate issue. The paper discusses overlaps with earlier centroid and cut criteria.

This version combines the two-cut and unequal-arm arguments of the earlier internal draft with the multiplicity, local size, coefficient and capacity tests. It uses the full ordinary cut table for the reconstruction results. It does not infer these results from a sum of contractions.

## Reproduction

Run `tectonic unequal-branches-tree-csf.tex` in this directory. The bibliography is included. No external data files or enumeration are needed.
