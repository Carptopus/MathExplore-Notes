# The worst-case unimodality threshold for clique coronas

Carptopus · v0.1-beta · English preprint. Internally audited; external review pending.

Public preprint v0.1-beta, 30 November 2026:
[version DOI](https://doi.org/10.5281/zenodo.24672310) ·
[concept DOI](https://doi.org/10.5281/zenodo.24672309) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/d5adaefa4febb143f7e57195801d5d91d27e76fa/research/clique-corona-unimodality).
Not externally peer reviewed.

[PDF](clique-corona-unimodality.pdf) · [LaTeX source](clique-corona-unimodality.tex) ·
[SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

For an \(n\)-vertex graph \(H\), let \(H\circ K_p\) be the graph obtained by
attaching a private copy of the complete graph \(K_p\) to each vertex and
joining that vertex to all \(p\) new vertices. Let \(T(n)\) be the least
positive integer \(t\) such that every \(n\)-vertex base \(H\) and every
integer \(p\ge t\) give a unimodal independence polynomial
\(I(H\circ K_p;x)\).

The paper proves
\[
  T(n)=\Theta(n^{1/3}) \qquad (n\to\infty).
\]
More explicitly, unimodality is guaranteed when
\(n+1\le(p+1)p^2\), while for every sufficiently large \(n\) there is a
connected \(n\)-vertex base graph that fails at attachment size of order
\(n^{1/3}\). The constants in the two bounds are not claimed to be optimal,
and the result does not assert log-concavity of the entire independence
polynomial.

The prior sufficient condition of
[Hoang, Levit, Mandrescu and Pham](https://doi.org/10.26493/1855-3974.3383.3c7)
is on the square-root scale. Unimodality for all attachment sizes is false at
\(p=1\); the single-leaf counterexamples recorded by
[McBee](https://hexagonmath.org/pdf/2611.01250v1) predate this paper. Thus the
contribution is the matching asymptotic threshold, not the first disproof of
the unrestricted conjecture.

This preprint has passed internal proof and complete-manuscript audits within
their stated scopes. It has not received external mathematical review or
formal peer review, and no worldwide-priority claim is made. There is no
computational supplement.

To build, compile `clique-corona-unimodality.tex` with pdfLaTeX twice. Codex
assisted with research, writing, and verification; Carptopus is the sole author
and takes responsibility for the mathematical claims and final text.
