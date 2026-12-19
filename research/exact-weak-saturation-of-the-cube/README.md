# The weak saturation number of the cube in complete graphs

Carptopus · v0.1-beta · English preprint. Internally audited; external review pending.

Public preprint v0.1-beta, 19 December 2026:
[version DOI](https://doi.org/10.5281/zenodo.25402011) ·
[concept DOI](https://doi.org/10.5281/zenodo.25402010) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/a16a912672b93404ff12fe1d477d1133b54e681e/research/exact-weak-saturation-of-the-cube).

[PDF](exact-weak-saturation-of-the-cube.pdf) · [LaTeX source](exact-weak-saturation-of-the-cube.tex) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

Let \(G\) be a spanning subgraph of \(K_n\). It weakly saturates the
three-dimensional cube \(Q_3\) if its missing edges can be added one at a
time, each addition completing a copy of \(Q_3\) on eight vertices; copies
may have extra edges on their vertex set. For \(n\ge9\), the paper proves
that every such \(G\) with \(m\) edges satisfies \(4m\ge7n-1\). Together with
the earlier upper bound, this gives
\[
\mathrm{wsat}(K_n,Q_3)=\left\lfloor\frac{7n+2}{4}\right\rfloor
\qquad(n\ge9).
\]
The value at \(n=8\) is \(15\), and for \(n\le7\) only the complete graph
works.

The general formula was stated as Conjecture 1.6 by
[A. Ferudun](https://doi.org/10.5281/zenodo.23483625), who also recorded
the values through order \(13\) and a weaker general lower bound. The
[earlier paper](https://doi.org/10.5281/zenodo.22254558) supplies the
small exact values, the construction, and the four-vertex extension
producing the upper bound. The new contribution here is the matching lower
bound for every order from \(n=9\) onward. This paper does not claim the
first statement of the general formula.

The proof starts with four linear constraints per edge. A minimal
counterexample would have exactly one independent relation among its
initial constraints, supported on an initial \(K_{2,3}\). Giving the edges
of a larger complete bipartite subgraph for free yields equality in a
relative edge budget, which is ruled out by analysing witnesses up to the
first of three specified events. The paper also supplies exact checks of
the determinant, orthogonality identities, ranks, and bounded integer
tables used in those reductions.

The manuscript passed an internal mathematical review and PDF artifact
audit within their stated scopes. External mathematical review and formal
peer review are pending.

## Verification and build

The finite checks use only the Python standard library, with Python 3.10 or
later. From the repository root, run:

```console
python -B research/exact-weak-saturation-of-the-cube/verify_bounds.py
```

The script checks a determinant equal to \(2^{25}\), 144 orthogonality
identities, ranks 8 and 11 for the relevant spaces, three surviving rows
in the relative-sparsity argument, and ten rows for the two-cube bound
before compression. It does not search graphs of increasing order or
replace the manuscript proof. The earlier paper has a separate
[verification package](../small-exact-values-dense-anchor-weak-cube-saturation/verification/README.md)
for its small-order enumerations and explicit constructions. The frozen
PDF was built from the accompanying LaTeX source with Tectonic.

OpenAI Codex assisted with research, verification, and manuscript
preparation. Carptopus is the sole author and assumes responsibility for
the mathematical claims and final text.
