# Interlacing for Singly Notched Radii in Punctured Polygons

Carptopus · v0.1-beta · English preprint. Internally audited; external review pending.

[Version DOI](https://doi.org/10.5281/zenodo.24644524) · [Concept DOI](https://doi.org/10.5281/zenodo.24644523) · [BibTeX](CITATION.bib)

[PDF](main.pdf) · [LaTeX source](main.tex) · [Verification](verification/README.md) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

We construct a singly notched radius in a once-punctured hexagon whose
principal-coefficient \(F\)-polynomial, under the uniform specialization
that sets all coefficient variables to \(q\), is unimodal but not almost
interlacing. This is a counterexample to the universal almost-interlacing
assertion for tagged arcs stated as Theorem 13 in Kang--Lee--Lim,
arXiv:2508.04396v4.

For radii in plain triangulations without self-folded triangles, with \(s\)
spokes at the puncture, the paper gives sharp replacement statements. If the
corners cut off between consecutive crossings all lie on the same side of the
radius, the polynomial is unimodal and is almost interlacing exactly when the
number of crossings is less than \(s\). If the side changes exactly once, the
coefficients satisfy the full interlacing inequalities, in a direction
determined by the two run lengths; they are symmetric exactly when those
lengths agree. All parameters of the one-change theorem occur on punctured
polygons. The paper does not give a general classification for two or more
changes of side.

This preprint has passed internal proof, freshness, and complete-manuscript
audits within their stated scopes. It has not received external mathematical
review or formal peer review, and no worldwide-priority claim is made. The
bounded exact verification in `verification/` checks the displayed
counterexample and its dual; it is not itself a proof of the general
statements.

To build, compile `main.tex` with pdfLaTeX twice. Codex assisted with research,
writing, and verification; Carptopus is the sole author and takes
responsibility for the mathematical claims and final text.
