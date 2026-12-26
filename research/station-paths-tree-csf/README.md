# Chromatic symmetric reconstruction of paths of rooted trees

Carptopus · v0.1-beta · 26 December 2026

English preprint. Internally audited; external mathematical review and formal
peer review pending.

Public preprint v0.1-beta, 26 December 2026:
[version DOI](https://doi.org/10.5281/zenodo.25653902) ·
[concept DOI](https://doi.org/10.5281/zenodo.25653901) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/838e9c3957ede6c339d0380ec7a044509bd88504/research/station-paths-tree-csf).

[PDF](station-paths-tree-csf.pdf) · [LaTeX source](station-paths-tree-csf.tex) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt)

## Can a path be recovered when its pieces are not marked?

Take a sequence of rooted trees, called stations, and connect successive
roots by edges. Then forget the station roots and the joining edges. For
every cut set record the sizes of the remaining pieces, with multiplicity.
For a tree these counts are equivalent to the ordinary chromatic symmetric
function. A competitor can be any finite tree, without a proposed station
decomposition.

**Equal orders.** With seven stations or at least nine, when all stations are
arbitrary rooted trees of the same order, the invariant identifies the
resulting tree among all trees. The stations need not be isomorphic. There is
no statement here for eight stations; that gap is not asserted to be a
counterexample.

**Orders divisible by a common scale.** Let the scale $s\ge2$ be an integer.
Suppose every station order is a positive multiple of $s$, and every branch
at a station root has fewer than $s$ vertices. Then the invariant recovers
the sequence of station orders **up to overall reversal**. If that sequence
is not palindromic, the whole tree is identified. In the palindromic case the
paper separates recovery of the low-weight station data from recovery of all
rooted shapes and gives further sufficient conditions for the whole tree.

One such condition does not require divisibility: for at least three stations
whose palindromic orders do not increase from either end toward the centre,
it is enough that the end gap is at least $s-1$, or that the two end labels
defined in the paper differ.

## Why longer observations matter

Sort the counts by the number of pieces of size at least $s$, retaining all
smaller sizes. For every $s\ge4$ and every fixed depth, the paper constructs
two scale-$s$ station paths that agree on that many initial layers but differ
in the full invariant. They can even share the palindromic order sequence,
the small-rooted data, and the multiset of full rooted station types. Thus
agreement on a fixed number of layers cannot establish equality of the whole
invariant. This is a limit on a particular truncation, not a counterexample
to full reconstruction.

The paper does not settle the reconstruction of all trees or all station
paths.

## Related work

The [star-cut and tied-branch paper](https://doi.org/10.5281/zenodo.25490356)
already covers a three-station path at scale $s$ when $s\ge2$. The
[three-branch-vertex](https://doi.org/10.5281/zenodo.22813491) and
[four-branch-vertex](https://doi.org/10.5281/zenodo.25411511) results bound
the number of branch vertices, which station paths need not do. The
[unequal-branch](https://doi.org/10.5281/zenodo.25497458) and
[contraction-sum](https://doi.org/10.5281/zenodo.25497225) papers impose
different size, multiplicity, or input conditions. Recognizing a
[uniform rooted product](https://doi.org/10.5281/zenodo.25647288) is distinct
from ordering arbitrary equal-order stations. These comparisons delimit
scope and do not claim global priority.

## Reproduction

Run `tectonic station-paths-tree-csf.tex` in this directory. The bibliography
is included in the source. The proofs require no computational search or
external data files.

## License

The manuscript and documentation are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
