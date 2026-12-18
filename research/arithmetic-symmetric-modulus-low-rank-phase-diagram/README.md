# Sharp Schatten constants for the arithmetic symmetric modulus

Author: Carptopus · Version 0.1-beta · 15 October 2026

Published preprint: [Version DOI](https://doi.org/10.5281/zenodo.23395582) ·
[Concept DOI](https://doi.org/10.5281/zenodo.23395581). The Zenodo archive
preserves the first fixed public package at Git commit
`c133e6ffda7bf652e375a43bce77b09a5e35e7cb`. This repository also
includes the DOI and a [correction to Section 5](#correction-to-section-5).
The archived manuscript, TeX, PDF and verification sources are unchanged.

- [Manuscript](manuscript.md)
- [PDF](paper/main.pdf) · [LaTeX source](paper/main.tex) · [BibTeX](CITATION.bib)
- [Verification instructions](verification/README.md)
- [Artifact checks](paper/ARTIFACT-CHECK.md) · [Build instructions](paper/README.md)
- [File hashes](SHA256SUMS.txt)

## The question and the sharp constants

For complex square matrices, write

$$
S(A)=\frac{|A|+|A^*|}{2},\qquad T=\sum_{j=1}^{m} A_j,\qquad D=\sum_{j=1}^{m}S(A_j).
$$

[MI-09](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/main/matrix-inequalities-and-norms/MI-09/README.md)
asks for the smallest constant $C$ such that
$\|S(T)\|_p\le C\|D\|_p$ in the Schatten $p$-norm. In both cases below
the answer is independent of the number of summands $m\ge 2$.

- **Dimension two.** [Theorem 1.1 and Corollary 1.2](manuscript.md?plain=1#L84-L125)
  give an explicit one-variable maximum for every $1<p<\infty$.
  For the Frobenius norm ($p=2$), the answer is approximately $1.01789849$.
- **Dimension three or higher, with $\operatorname{rank}T\le 2$.**
  [Theorem 1.3](manuscript.md?plain=1#L129-L138) gives the sharp Frobenius
  constant $\sqrt{3\sqrt{2}}/2$. The rank restriction applies to the sum.

Beyond those exact layers, it proves that the natural nilpotent candidate curve
fails in some finite dimension for every $1<p<2$, and proves the cubic candidate
bound on two natural rank-two Gram strata: equal nonzero singular values and
commuting compressed positive factor.

The paper leaves higher dimensions at unrestricted rank and the general
rank-two case for finite $p>2$ outside its exact results. Zhang's
$p=\infty$ endpoint is background. The October literature review did not
have access to the versions of record of Zhang and Bourin–Lee.

## Correction to Section 5

**18 December 2026.** In the [second branch following (5.5)](manuscript.md?plain=1#L698-L718),
the trace $4\sqrt r/(1+u)$ belongs to $D=\operatorname{diag}(d,e)$.
The displayed direct sum represents the larger block $B$ of (2.1). Its trace is

$$
\operatorname{tr} B=4\sqrt r+2e=2(d+e)=2\operatorname{tr}D.
$$

Equation (5.1) uses the trace of $D$ as intended. For finite $1<p<\infty$
the [minimum occurs on the first branch](manuscript.md?plain=1#L728-L743),
so the correction leaves the sharp constant and the extremizers unchanged.

For completeness, if $D$ is singular in dimension two, each positive
semidefinite term $|A_j|$ and $|A_j^*|$ vanishes on its kernel. Thus
every $A_j$ acts within the same subspace of dimension at most one,
where the scalar triangle inequality suffices.

## Subsequent work

[Yi Yu's notes, Sections 2–3](https://github.com/yy5652-hash/open-research-notes-2026/blob/25e6a067f1ce82066b5d09dcb91c142690645d0f/frobenius_triangle/README.md)
point out the trace issue, independently derive the two-dimensional formula
and study the equality cases. The [MI-09 catalogue](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/main/matrix-inequalities-and-norms/MI-09/README.md)
discusses Theorem 1.3 alongside later work on the full-rank case in dimension
three.

## Review status

This is a **Public Beta** preprint. The writing-preparation proof audit passed;
the complete-manuscript review passed after revision with confidence 0.99; and
the source-to-TeX conversion, 19-page PDF build, full-page inspection, 101 equation
tags and 106 links passed separately. These checks were internal. The external
work above concerns specific results. Formal peer review remains pending.

Codex assisted with mathematical exploration, proof checking, literature
comparison, computational regression checks and writing. Carptopus is the sole
author and bears sole responsibility for the content. Codex is not an author or
responsible author.

Manuscript and documentation: [CC BY 4.0](LICENSE.md). Verification code:
[MIT](verification/LICENSE-CODE-MIT.txt).

Keywords: mathematics; matrix analysis; operator symmetric modulus; Schatten
norms; sharp matrix inequalities; low-rank matrix inequalities; extremal matrix
inequalities; AI-assisted mathematics.
