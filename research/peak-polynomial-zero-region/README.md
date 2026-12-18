# A sharp zero region for peak polynomials

Carptopus · v0.1-beta · English preprint. Internally audited; external review pending.

Public preprint v0.1-beta, 29 November 2026:
[version DOI](https://doi.org/10.5281/zenodo.24648477) ·
[concept DOI](https://doi.org/10.5281/zenodo.24648476) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/1171fdbfd299dc12e29ec4acac45e112af117cab/research/peak-polynomial-zero-region).
Not externally peer reviewed.

[PDF](main.pdf) · [LaTeX source](main.tex) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

For every nonempty admissible peak set whose largest peak position is $m$,
every zero of the peak polynomial lies in the closed disk $|z|\le m$ and in
the half-plane $\operatorname{Re}z\ge -3$. The only zero on the disk boundary
is $m$. The only zero on the bounding line, among all nonempty admissible
peak sets, is $-3$ for $\{2,4\}$. The empty set gives the constant
polynomial $1$ and is treated separately.

The disk corollary follows by combining Li's coefficient concavity with
Bencs's binomial-basis comparison. The proof of Conjecture 6.4 is independent
of the [real-rootedness classification for Conjecture 6.5](https://doi.org/10.5281/zenodo.24646744).

## Related work (18 December 2026)

Ali Romman's [proof of Conjecture 6.4](https://github.com/aliromman/math/pull/117)
was merged on 28 November 2026, one day before this preprint appeared.
His [theorem](https://github.com/aliromman/math/blob/8769f9c9d42d0678b5921e90975e21d15703a3ae/conjectures/PeakRootBounds/Statement.lean#L12-L14)
gives both bounds. For the half-plane estimate,
[Romman's paper](https://doi.org/10.5281/zenodo.25175468) tracks two
weighted bounds across successive peaks. This paper instead bounds the
modulus of a sum with nondecreasing coefficients after reflection.

Both papers give examples attaining the bounds. This paper also classifies
all cases of equality on the [circle](main.tex#L119-L137) and the
[vertical line](main.tex#L305-L360). These uniqueness statements can also
be obtained by checking when Romman's estimates are strict.

## Verification and authorship

This preprint has passed internal proof and complete-manuscript audits within
their stated scopes. It has not received external mathematical review or
formal peer review, and no worldwide-priority claim is made. There is no
computational supplement.

To build, compile `main.tex` with pdfLaTeX twice. Codex assisted with research,
writing, and verification; Carptopus is the sole author and takes
responsibility for the mathematical claims and final text.
