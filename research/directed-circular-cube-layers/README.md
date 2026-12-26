# Elementary positivity and unimodality in two families for directed circular cubes

Carptopus · v0.1-beta · English preprint. Internally audited; external review pending.

Public preprint v0.1-beta, 8 December 2026:
[version DOI](https://doi.org/10.5281/zenodo.24971451) ·
[concept DOI](https://doi.org/10.5281/zenodo.24971450) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/5bbf20d52a66509828e96779e5745adf5568b39c/research/directed-circular-cube-layers).

[PDF](cube-layers.pdf) · [LaTeX source](cube-layers.tex) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

Let \(C_n^{(3)}\) be the digraph on \(n\) cyclically ordered vertices with
arcs of forward steps \(1,2,3\). For \(n=4m+2\) with \(m\ge2\), the paper
proves that the elementary coefficients of the chromatic quasisymmetric
function are nonnegative, symmetric about \(3n/2\), and unimodal in two
families of partitions of length \(m\): partitions with no part \(1\), and
partitions
\[
(3m+1-k,3,2^k,1^{m-2-k}), \qquad 0\le k\le m-2.
\]
For the first family, a finite certificate for five local matrices is
extended to arbitrary alphabet size by an interval recurrence. The second
proof uses a source-restricted recursion on acyclic orientations and does
not require a computation.

The endpoint \(k=m-2\) of the second family also belongs to the first. The
paper does not prove unimodality for the entire longest layer of \(C_n^{(3)}\),
does not cover arbitrary step sets, and does not resolve Ellzey's general
conjecture.

This preprint extends the setting of the earlier
[directed circular square preprint](https://doi.org/10.5281/zenodo.24751240)
from forward steps \(1,2\) to the additional forward step \(3\). The existing
square theorem is an input and is not restated as a new result here.

The proof and complete manuscript passed internal audits within their stated
scopes. External mathematical review and formal peer review are pending. The
claims should not be described as externally validated or as a complete
solution of the full directed circular cube problem.

The later [One large part and two-part coefficients for augmented directed
circular squares](https://doi.org/10.5281/zenodo.25660973) extends this line
to all residues \(n=4m+c\) for the one-large-part family and proves
nonnegativity for a two-nonunit-part family at \(c=2\), including cases
outside the two families above. It does not subsume the no-part-1 family and
does not claim unimodality for its two-part coefficients.

## Verification and build

The verification scripts use Python and SymPy. From the repository root, run:

```powershell
python -B research/directed-circular-cube-layers/verification/local_words.py
python -B research/directed-circular-cube-layers/verification/companion.py
```

The scripts check the five local word identities and the finite-prefix and
interval-extension steps for the first family. They do not verify the second
family, which is proved in the manuscript, and finite checks do not replace
the general proof. The frozen PDF was built with Tectonic from the accompanying
LaTeX source.

OpenAI Codex assisted with research, verification, and manuscript preparation.
Carptopus is the sole author and assumes responsibility for the mathematical
claims and final text.
