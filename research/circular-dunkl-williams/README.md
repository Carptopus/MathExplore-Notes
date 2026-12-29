# The lower endpoint of the finite-exponent circular Dunkl–Williams constants

Carptopus · v0.1-beta · English preprint · Internally audited; external review pending

Public preprint v0.1-beta, 29 December 2026:
[Version DOI](https://doi.org/10.5281/zenodo.25740025) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25740024) ·
[First public package](https://github.com/Carptopus/MathExplore-Notes/tree/83971d567ff8ab15a471544a9ad2f8e21d0f3440/research/circular-dunkl-williams).

[PDF](circular-dunkl-williams.pdf) · [LaTeX source](circular-dunkl-williams.tex) · [BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt)

## When does a circle average detect an inner product?

Take two unit vectors $u,v$ in a nonzero complex Banach space. Rotate the second vector through every phase, add it to the first and average the resulting lengths using a fixed exponent $1\le q<\infty$:

$$
M_q(u,rv)=\left(\int_0^{2\pi}\lVert u+r e^{i\theta}v\rVert^q\,\frac{d\theta}{2\pi}\right)^{1/q}.
$$

The circular Dunkl–Williams constant is the supremum of $(1+r)M_q(u,v)/M_q(u,rv)$ over these pairs and $0\le r\le 1$. At $r=1$ the ratio is always $2$. [Li, Zhao and Li, §7, last question](https://arxiv.org/html/2612.38658v1#S7) ask when it never exceeds $2$.

**Version 0.1-beta gives the classification for each fixed finite exponent.**

- For $q\ne 4$, equality of the constant to $2$ is equivalent to the given norm coming from a complex inner product.
- For $q=4$, the exact condition is that on every two-dimensional complex subspace, the fourth power of the norm is a polynomial of degree two in the coordinates and degree two in their conjugates, homogeneous in each group.

For example, on $\mathbb C^2$ take the norm $(|z_1|^4+|z_2|^4)^{1/4}$. It satisfies the quartic condition but fails the parallelogram law. Its circular constant is therefore $2$ at $q=4$ and strictly larger at every other finite exponent in the range.

## What the proof adds

[Li, Zhao and Li, §6](https://arxiv.org/html/2612.38658v1#S6) already establish sufficiency for Hilbert spaces and, at exponent four, for complex $L_4$ spaces. The polynomial class is classical; see [Reznick, Corollary 15](https://msp.org/pjm/1978/74-1/pjm-v74-n1-p23-s.pdf#page=13).

The main task is necessity. Starting with the equality alone, the proof derives smoothness away from zero on each two-dimensional complex subspace. Differentiating a rescaled integral gives two constraints on the angular dependence of the third derivatives. One constraint vanishes precisely at $q=4$. The proof includes $q=1$ and works in arbitrary dimension. It does not identify the quartic condition with an embedding into $L_4$.

The source contains the bibliography and the entire proof. Compile with Tectonic or run pdfLaTeX until references settle. No numerical certificate is needed.

OpenAI Codex assisted with research and writing. Carptopus is responsible for the manuscript. The manuscript, LaTeX source and documentation are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
