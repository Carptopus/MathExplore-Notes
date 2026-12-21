# Two-component statistics and tree reconstruction from an unweighted contraction sum

Carptopus · v0.1-beta · 21 December 2026

English preprint. Internally audited; external mathematical review and formal
peer review pending.

Public preprint v0.1-beta, 21 December 2026:
[version DOI](https://doi.org/10.5281/zenodo.25497225) ·
[concept DOI](https://doi.org/10.5281/zenodo.25497224) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/400e24ac597aea582ad19af8e2261fb5ab8ffd7c/research/contraction-sum-tree-csf).

[PDF](contraction-sum-tree-csf.pdf) · [LaTeX source](contraction-sum-tree-csf.tex) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

## What survives when the cards are added together?

Contract one edge of a tree. Count the merged vertex **once**, with no label on it. On the resulting tree, cut edges in every possible way and tally the lists of component sizes. Repeat for every edge of the original tree and add the tallies. Only the sum is given: the input does not list the contribution of each individual edge.

For **every tree on at least 100,000 vertices**, the sum determines how often two components of specified sizes occur together in the *original* tree, separately for every number of edges cut. The components are distinct and ordered. For instance, a cut into pieces of sizes 2, 2 and 5 contributes twice to the entry (2, 2) and twice to (2, 5). The threshold is sufficient, not claimed to be sharp.

The proof examines the first number of cuts at which two trees could disagree on these pair counts. An estimate for integer polynomials and a bound coming from the geometry of two subtrees give incompatible requirements on this first disagreement. This argument does not assume that all earlier lists of sizes have already been recovered.

## When can we recover the tree?

The pair counts alone, without a large-order assumption, suffice in two different situations:

1. There is a unique edge maximizing the size of the smaller side. Write the side sizes as $M<B$. At the endpoint on the larger side, every branch inside that side has at most $B-M+1$ vertices. No such bound is imposed on the smaller side.
2. Attach two rooted trees of orders $M$ and $v$ to the root of a third of order $c$, with $c<v<M<v+c$. Let $u,t$ be the largest sizes of branches at the respective arm roots, measured within the arms. It suffices that $u<v$, $u\ne t$ and $2\max(u,t)\le M+c$. The largest internal size can occur many times on the arm where it occurs.

The second case lies outside the first: the larger side has order $B=v+c$, and its branch of order $v$ exceeds $B-M+1$. Neither theorem requires a proposed decomposition of a competing tree. Combining either with the pair-count theorem gives a reconstruction result from the sum for $n\ge100000$.

The paper also recovers connected-set counts by size and boundary for $n\ge5$, and complete cut layers for a growing range of cut counts. The result using the connected-set counts of an individual contracted tree requires **additional information**. The paper does not recover all cut layers from the sum in general or resolve Stanley's question for all trees.

## Relation to earlier work

The [three-branch-vertex](https://doi.org/10.5281/zenodo.22813491), [four-branch-vertex](https://doi.org/10.5281/zenodo.25411511) and [star-cut and tied-branch](https://doi.org/10.5281/zenodo.25490356) papers start from the original tree's full chromatic symmetric function. Here the input is the sum after ordinary contractions. The distinction is in the input as well as the class of trees.

Statistics of disjoint vertex sets are studied by [Liu and Tang](https://arxiv.org/abs/2411.18972v2). Recovering the connected two-component part is not recovery of the entire higher-order invariant. The new comparison concerns what can be obtained from a contraction sum, not the introduction of marked components.

## Reproduction

Run `tectonic contraction-sum-tree-csf.tex` in this directory. The bibliography is included. The proofs require no enumerations or external data files.
