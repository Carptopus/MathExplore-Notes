# Visible cores and sparse weight exceptions in chromatic symmetric reconstruction of trees

Carptopus · v0.1-beta · 26 December 2026

English preprint. Internally audited; external mathematical review and formal
peer review pending.

Public preprint v0.1-beta, 26 December 2026:
[version DOI](https://doi.org/10.5281/zenodo.25653874) ·
[concept DOI](https://doi.org/10.5281/zenodo.25653873) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/838e9c3957ede6c339d0380ec7a044509bd88504/research/visible-cores-tree-csf).

[PDF](visible-cores-tree-csf.pdf) · [LaTeX source](visible-cores-tree-csf.tex) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt)

## What can a few different leaf counts reveal?

Start with any finite tree as a skeleton. Attach a positive number of new
leaves to every skeleton vertex, except at exactly one or two vertices whose
positive leaf counts differ from one common background count. At least one
vertex must retain the background count. The exceptional deviations from that
background may be negative, so an exception may attach fewer leaves than the
background. The two exceptions may have equal counts, and their deviations
may cancel.

Cut any subset of edges of the resulting tree. Record only the sizes of the
pieces, not their locations. Count how many cuts give each list of sizes.
**This table determines the entire tree among all finite trees.** Neither the
skeleton nor the positions or counts of the exceptions are supplied. For
trees, this cut table is equivalent to the ordinary chromatic symmetric
function.

The proof isolates the contribution of the exceptional positive leaf
attachments after fixing the background term. It does not require the
exceptional weights to be separated from the background by divisibility or
size. Equal exceptions and a positive deviation balanced by a negative one
are allowed.

This sparse-exception result concerns trees built from a skeleton with the
specified positive leaf attachments. It is not a reconstruction theorem for
every proper tree or for every tree. In particular, attaching the same
positive number of leaves at every skeleton vertex preserves equality of the
original cut tables, so the general tree problem is not removed by that
uniform construction.

## Other reconstruction criteria

The paper also gives separate sufficient criteria using visible boundary
pieces, repeated leaf classes, and blocks assembled at common centres.

When large rooted pieces are joined at their roots according to a tree, the
first criterion uses unique linear labels at the leaves and a no-third-label
condition on pairs of leaf labels. It recovers the quotient tree, the
positions of those labels, and sums of piece orders along leaf-to-leaf paths.
Further conditions recover the rooted pieces themselves. Other sections give
criteria for absorbing repeated leaf classes, including attachments of
unbounded depth, and for assembling blocks whose centres may have the same
weight as skeleton leaves.

These criteria are alternatives. They are sufficient conditions and do not
cover every proper tree or every tree.

## Related work

The [three-branch-vertex](https://doi.org/10.5281/zenodo.22813491) and
[four-branch-vertex](https://doi.org/10.5281/zenodo.25411511) results bound
the number of branch vertices. The
[star-cut and tied-branch](https://doi.org/10.5281/zenodo.25490356) result
uses centroid-like cut thresholds, the
[contraction-sum](https://doi.org/10.5281/zenodo.25497225) result changes the
input, and the
[unequal-branch](https://doi.org/10.5281/zenodo.25497458) result uses
two-cut and local capacity criteria. The present paper has distinct
hypotheses and does not subsume these results.

[Joint core reconstruction](https://github.com/1337isnot1337/solved-conjectures/blob/d63e966fcee6a368f4856f4e8db3a056e40b2a49/results/stanley-joint-core-reconstruction/PROOF.md)
already treats some exceptional weights. The contribution here is to avoid
arithmetic separation of those weights. The paper also compares its criteria
with existing position, distance, exchange, and repeated-leaf results. It
does not claim global priority.

## Reproduction

Run `tectonic visible-cores-tree-csf.tex` in this directory. The bibliography
is included in the source. The proofs require no computational search or
external data files.

## License

The manuscript and documentation are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
