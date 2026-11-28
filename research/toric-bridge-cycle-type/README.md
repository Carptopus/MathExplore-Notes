# The Cycle Type of Toric Promotion on Bridge Sums

Carptopus · v0.1-beta · English preprint. Internally audited; external review pending.

[Version DOI](https://doi.org/10.5281/zenodo.24631535) · [Concept DOI](https://doi.org/10.5281/zenodo.24631534) · [BibTeX](CITATION.bib)

For two connected simple graphs joined by a single bridge, the cycle type of
single-step toric promotion is determined by the cycle types of the two
separate scan permutations. For sides of sizes a and s with N = a + s, a pair
of scan cycles of lengths ar and st contributes
N·C(N−2, a−1)·gcd(r, t) orbits of least period N(N−1)·lcm(r, t). Iterating
the formula gives a least-common-multiple law for the components left after
all bridges are deleted, so the way those components are reconnected by
bridges preserves the cycle type.

[PDF](main.pdf) · [LaTeX source](main.tex) · [Verification](verification/README.md) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

This result reads the explicit local cycle counts of the preceding
[First Returns and Orbit Counts for Toric Promotion on Unicyclic Graphs](../toric-unicyclic-promotion/README.md)
and combines several cycles. It does not replace the per-state winding test
given there, and it does not determine the internal cycle distribution of a
bridge-free component.

To build, compile main.tex with pdfLaTeX twice. Codex assisted with research
and writing; Carptopus is the sole author and takes responsibility for the
paper.
