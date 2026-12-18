# Real-rooted peak polynomials: the classification of Billey--Fahrbach--Talmage

Carptopus · v0.1-beta · English preprint. Internally audited; external review pending.

Version DOI: [10.5281/zenodo.24646744](https://doi.org/10.5281/zenodo.24646744) ·
Concept DOI: [10.5281/zenodo.24646743](https://doi.org/10.5281/zenodo.24646743) ·
[BibTeX](CITATION.bib)

[PDF](main.pdf) · [LaTeX source](main.tex) · [Verification](verification/README.md) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

For nonempty admissible peak sets, Billey, Fahrbach, and Talmage listed the
sets whose peak polynomials they conjectured to be real-rooted and proved
that every polynomial on the list has only integer roots. This paper proves
the converse. Every nonempty admissible peak set off their list gives a peak
polynomial with a nonreal conjugate pair. Equivalently, real-rootedness occurs
exactly for the four isolated sets $\{2\}$, $\{3\}$, $\{2,4\}$, and
$\{3,5\}$, for a last gap equal to $3$, or for last two gaps equal to
$(3,2)$. The empty set gives the constant polynomial $1$ and is treated
separately.

The proof uses the fixed public density, moment, and last-real-root results of
Aurantium. Those inputs and the known positive direction in the Billey--
Fahrbach--Talmage paper are not claimed here. This preprint does not prove
their distinct complex-root bound in Conjecture 6.4 or their Conjecture 6.6.

## Related work (18 December 2026)

Ali Romman's [proof of Conjecture 6.5](https://github.com/aliromman/math/pull/118)
was merged on 28 November 2026, one day before [this preprint appeared](https://github.com/Carptopus/MathExplore-Notes/commit/916846cc032371391ccc7954674b75aa6d281b67).
The [six cases in his theorem](https://github.com/aliromman/math/blob/c21d6a0af4370b1b630f92a76f8a36316edee850/conjectures/BilleyFahrbachTalmageClassification/Statement.lean#L14-L27)
give the same classification for nonempty admissible sets.

The proofs differ when the last five peaks are $m-8,m-6,m-4,m-2,m$.
[Romman's paper](https://doi.org/10.5281/zenodo.25175464) rules out
real-rootedness by studying growth along a vertical line. The
[disk argument here](main.tex#L524-L532) uses Rouché's theorem and an
exact rational certificate to locate a nonreal zero. The open disk of
radius $1/2$ centered at $m-7+5i/2$ contains exactly one zero, counted
with multiplicity.

## Verification and authorship

This preprint has passed internal proof and complete-manuscript audits within
their stated scopes. It has not received external mathematical review or
formal peer review, and no worldwide-priority claim is made. The exact
verification in `verification/` checks the finite circle inequalities used in
the proof; it is not itself a proof of the classification.

To build, compile `main.tex` with pdfLaTeX twice. Codex assisted with
research, writing, and verification; Carptopus is the sole author and takes
responsibility for the mathematical claims and final text.
