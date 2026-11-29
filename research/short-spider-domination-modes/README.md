# Leaf deletion and the modes of domination polynomials of short spiders

Carptopus · v0.1-beta · English preprint. Internally audited; external review pending.

Public preprint v0.1-beta, 29 November 2026:
[version DOI](https://doi.org/10.5281/zenodo.24651509) ·
[concept DOI](https://doi.org/10.5281/zenodo.24651508) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/e37947a47d08dc7a2b825ad0756816c3097dc884/research/short-spider-domination-modes).
Not externally peer reviewed.

[PDF](main.pdf) · [LaTeX source](main.tex) ·
[Computational supplement](verification/short-spider-certificate.zip) ·
[Verification instructions](verification/README.md) ·
[SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

Let every leg of a spider have length at most three. Count dominating sets by
their size; a mode is a size at which this count is largest. After deleting a
leaf, one can select a mode before and a mode after so that the two sizes
differ by at most one. If the smaller spider has at least 400 legs, every pair
works: deletion leaves the mode index unchanged or decreases it by one. The
distinction matters: the five-leaf star and the tree obtained by extending one
of its legs have mode sets \(\{3,4\}\) and \(\{4,5\}\).

The question is Conjecture 2.7 of
[Burcroff and O'Brien](https://doi.org/10.1016/j.disc.2023.113508)
(Conjecture 3.7 in [arXiv:2110.00709v1](https://arxiv.org/abs/2110.00709v1)).
The finite prefix \(L<400\) uses the original authors' reported base check of
their 400-leg theorem. The unbounded comparison uses
[Wang's theorem on the unimodality of each short spider](https://doi.org/10.5281/zenodo.20513066).
The contribution here compares the modes of two **different** graphs. A
curvature estimate handles large parameter families at once, and the
supplement certifies the remaining arithmetic progressions. Consequently, one
leg may have arbitrary length in the single-tree unimodality corollary. This
does not prove unimodality for spiders with several unrestricted legs.

This preprint has passed internal proof and complete-manuscript audits within
their stated scopes. It has not received external mathematical review or
formal peer review. The supplement contains the frozen verification programs
and reference data; it does not rerun the original authors' finite check or
prove Wang's theorem.

To build, compile `main.tex` with pdfLaTeX twice. Codex assisted with research,
writing, and verification; Carptopus is the sole author and takes
responsibility for the mathematical claims and final text.
