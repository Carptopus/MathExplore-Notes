# Symmetric Chain Decompositions of Circular Fence Ideal Lattices

Carptopus · v0.1-beta · English preprint. Internally audited; external review pending.

[Version DOI](https://doi.org/10.5281/zenodo.24634000) · [Concept DOI](https://doi.org/10.5281/zenodo.24633999) · [BibTeX](CITATION.bib)

For every positive even number of segments and every positive segment length,
the ideal lattice of a circular fence admits a symmetric saturated chain
decomposition, except when the cyclic list of segment lengths is a cyclic
shift of $(t,1,t,1)$. That exceptional family, the rank-unimodality
classification with exactly this exception, and the rank-polynomial
recurrences were established earlier by Kantarcı Oğuz and Ravichandran, and
by Kantarcı Oğuz, Özel and Ravichandran; the construction of the chains is
new.

[PDF](main.pdf) · [LaTeX source](main.tex) · [Verification](verification/README.md) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

The construction partitions the ideal lattice of the fence into two blocks:
the ideal lattice of a straightened fence, and the product of a chain with
the ideal lattice of a shorter fence. Both blocks keep the rank center of the
original lattice, and the cut is chosen so that neither smaller fence is
exceptional, which drives the induction in lexicographic order on the number
of vertices and the number of segments.

To build, compile main.tex with pdfLaTeX twice. Codex assisted with research
and writing; Carptopus is the sole author and takes responsibility for the
paper.

Follow-up: [Nested Chain Decompositions of Fence Ideal Lattices](../open-fence-nested-chains/README.md)
uses this circular classification as an input for odd-segment fences.
