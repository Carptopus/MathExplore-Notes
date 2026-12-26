# One large part and two-part coefficients for augmented directed circular squares

Carptopus · v0.1-beta · English preprint. Internally audited; external review pending.

Public preprint v0.1-beta, 26 December 2026:
[version DOI](https://doi.org/10.5281/zenodo.25660973) ·
[concept DOI](https://doi.org/10.5281/zenodo.25660972) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/ac091bbca39c0fc09bef21d8e594fc4abfa0cb1c/research/directed-circular-cube-extensions).

[PDF](cube-extensions.pdf) · [LaTeX source](cube-extensions.tex) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS) ·
[Verification files](verification/README.md) ·
[Reproducible archive](verification.zip) · [License](LICENSE.md)

Let \(C_n^{(a)}\) be the digraph on \(n\) cyclically ordered vertices with
arcs of forward steps \(1,\ldots,a\). For the directed circular cube
\(C_n^{(3)}\) with \(n=4m+c\), \(m\ge2\) and \(0\le c\le3\), the paper
establishes two coefficient results for partitions of length \(m\):

1. Every partition with exactly one part at least \(4\) has an elementary
   coefficient that is nonnegative, palindromic and unimodal about \(3n/2\).
   This covers all four residues \(c=0,1,2,3\).
2. For \(c=2\), every partition with exactly two parts different from \(1\)
   has a nonnegative elementary coefficient. The two distinguished parts
   may have either order, including the equal split; unimodality is not
   claimed for this family.

The corresponding augmented-square setting has a circular square with
forward three-step arcs added. A weighted orientation formula and a
maximum-colour deletion passage give the one-large-part result. The
two-part result combines exact finite certificates, monic recurrences and
a comparison uniform in the smaller nonunit part. Its verification
scripts check the finite certificates and transfer identities; the
manuscript supplies the arbitrary-order continuation, while the
one-large-part theorem does not depend on the programs.

The paper does not prove nonnegativity or unimodality for the whole
longest layer, arbitrary three-part partitions, arbitrary step sets or
Ellzey's general conjecture. It establishes nonnegativity only, not
unimodality, for the two-part family. The proof and manuscript passed
internal audits within these stated scopes. External mathematical review
and formal peer review are pending; the claims are not externally
validated.

## Relation to earlier work

The [directed circular squares preprint](https://doi.org/10.5281/zenodo.24751240)
treats unaugmented squares, with forward steps \(1,2\), for all
partitions. Its theorem is an input and yields the \(c=0\) case of the
one-large-part result by maximum-colour deletion; the previous paper's
full range is not counted as new here.

The [directed circular cube layers preprint](https://doi.org/10.5281/zenodo.24971451)
treats two families at \(c=2\): partitions with no part \(1\), and
\((3m+1-k,3,2^k,1^{m-2-k})\) for \(0\le k\le m-2\). The latter family is
contained in the first result above. The first result adds cases with
some parts \(1\) and at least two parts \(3\), among others. For the
second result, the earlier paper already covers \(m=2\) and the subfamily
whose smaller distinguished part is \(3\); the present contribution
includes all two-part cases with both distinguished parts at least \(5\)
for \(m\ge3\), and the equal split everywhere in its stated range. The
previous no-\(1\) family is not subsumed.

## Reproducible verification

The package keeps the five Python files and the seven-file
`verification/` directory in their original layout. The
`verification.zip` archive preserves that layout and includes the root
`SHA256SUMS`; its SHA-256 is
`90cc7cc4389356e14c4c16dd8c4b07b1c88af27ea6236354e04453ec08fd24a2`.
The checksums for the PDF, TeX source, five programs, verification README
and code license are in `SHA256SUMS`.

The programs use the Python standard library only and were tested with
64-bit CPython 3.13.11. From the package root, run each command in a
fresh process with assertions enabled:

```powershell
python -B -X utf8 verification/CIRCULAR-CUBE-REVERSE-0001/reverse_certificate.py
python -B -X utf8 verification/CIRCULAR-CUBE-REVERSE-0001/wrap_edges.py
python -B -X utf8 verification/CIRCULAR-CUBE-ALL-PAIRS-0001/small_side.py 2
python -B -X utf8 verification/CIRCULAR-CUBE-ALL-PAIRS-0001/small_side.py 4
python -B -X utf8 verification/CIRCULAR-CUBE-ALL-PAIRS-0001/opening.py tail
python -B -X utf8 verification/CIRCULAR-CUBE-ALL-PAIRS-0001/opening.py corner
```

All six commands should exit with status zero; expected finite counts and
resource notes are recorded in [verification/README.md](verification/README.md).
Finite checks support the written proof and do not replace its
general-order arguments.

OpenAI Codex assisted with research, verification and manuscript
preparation. Carptopus is the sole author and assumes responsibility for
the mathematical claims and final text.
