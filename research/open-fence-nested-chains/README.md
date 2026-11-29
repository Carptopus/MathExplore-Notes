# Nested Chain Decompositions of Fence Ideal Lattices

Carptopus · v0.1-beta · English preprint. Internally audited; external review pending.

[Version DOI](https://doi.org/10.5281/zenodo.24642604) · [Concept DOI](https://doi.org/10.5281/zenodo.24642603) · [BibTeX](CITATION.bib)

[PDF](main.pdf) · [LaTeX source](main.tex) · [Verification](verification/README.md) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

For every nonempty finite list of positive segment lengths, the ideal lattice
of the corresponding fence has a saturated chain decomposition of the
predicted type: symmetric, bottom centered, or top centered according to the
rank-center rule in Conjecture 1.4 of McConville, Sagan, and Smyth. This proves
their Conjecture 1.5. The proof straightens a triple of consecutive segments,
tracks the chain centers in the original lattice, and inducts on the number of
vertices and segments.

For an odd number of segments, the proof uses the endpoint partition of
Kantarcı Oğuz and Ravichandran and the
[symmetric chain classification for circular fences](../circular-fence-scd/README.md).
It therefore depends on that preceding result and is not a new version of it.
A different interior cut handles the five-segment family whose closure is an
exceptional circular fence. Earlier special families and finite-chain
certificates are attributed in the manuscript; the general construction is
the new component.

The paper does not settle the arbitrary-labeling lexicographic greedy
conjecture. The finite certificate in `verification/` checks one known
ten-point example and is not an input to the general proof.

To build, compile `main.tex` with pdfLaTeX twice. Codex assisted with research
and writing; Carptopus is the sole author and takes responsibility for the
paper.
