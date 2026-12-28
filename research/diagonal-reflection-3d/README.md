# Sharp volume bounds and stability for reflected diagonal joins in dimension three

Carptopus · v0.1-beta · 28 December 2026

English preprint. Internally audited; external mathematical review and formal
peer review pending.

Public preprint v0.1-beta, 28 December 2026:
[Version DOI](https://doi.org/10.5281/zenodo.25716918) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25716917) ·
[First public package](https://github.com/Carptopus/MathExplore-Notes/tree/5bc0b675891df59d442ae7c9dec7721aec1a39b4/research/diagonal-reflection-3d).

[PDF](diagonal-reflection-3d.pdf) · [LaTeX source](diagonal-reflection-3d.tex) ·
[BibTeX](CITATION.bib) · [Verification files](verification/README.md) ·
[Verification archive](verification.zip) · [SHA-256 checksums](SHA256SUMS.txt)

## What is being compared?

Take a three-dimensional convex body $K$ of positive volume and move its centroid to the origin. Choose $p$ points independently in $K$. This gives the product $K^p$ in $3p$ dimensions. Now add a second set of configurations: choose **one** point $x$ in $K$, reflect it through the origin, multiply by $r$, and put the same point $-rx$ in every position. Take the convex hull of both sets.

For example, when $p=2$ and $r=3$, we start with all pairs $(x,y)$ in $K^2$ and adjoin all pairs $(-3z,-3z)$ with $z$ in $K$. The resulting six-dimensional volume is at most **27 times** the starting volume. A tetrahedron attains 27, and no other shape does.

## Main result

Write $\Delta_p x=(x,\ldots,x)$ and let $T_p(r)$ be the volume of that convex hull divided by $|K|^p$. This first version proves:

- For every real $r\ge 3$ and every positive integer $p$, the same centroid gives $T_p(r)\le r^3$. The bound survives in the limit as $p$ tends to infinity.
- For $p=1$ every body attains equality. At each finite $p\ge 2$ and in the limit, equality characterizes tetrahedra.
- At finite $p\ge 2$, the closer the volume is to its maximum, the closer the body must be to a tetrahedron after an affine change of coordinates. With $Q$ any tetrahedron and $d_{\rm BM}$ the multiplicative Banach–Mazur distance allowing translations, an absolute constant $c>0$ gives

$$
27\left(1-\frac{T_p(r)}{r^3}\right)\ge
\frac{c}{p}\bigl(d_{\rm BM}(K,Q)-1\bigr).
$$

The order $1/p$ is optimal for an estimate uniform over $r\ge3$: it is already necessary at $r=3$. The best constant is not determined.

## How the proof works

Section 2 reduces all reflection factors to $r=3$. At this factor let $g_p=27-T_p(3)$. For every integer $p\ge2$,

$$
g_p=\frac{p-1}{(3p-1)(3p-2)}\left(20g_2+9(p-2)g_\infty\right).
$$

Both coefficients are nonnegative. It therefore suffices to bound the volume at order two and in the infinite-order limit. The coefficient of $g_2$ remains positive at every finite order, which also transfers strictness and the stability estimate.

- **Sections 3–4:** Areas of planar projections control $g_2$.
- **Section 5:** Circumscribed tetrahedra control $g_\infty$. Section 5.4 includes a finite inequality certified by [exact rational arithmetic](verification/check_s33.py). The [verification notes](verification/README.md) explain why 106 endpoint checks suffice and how to reproduce them without external packages.
- **Sections 6–7:** A local estimate near a tetrahedron and compactness give global stability. Cutting off one vertex of a tetrahedron shows why the coefficient must deteriorate with the order.

## Scope

For the original weight $t=r/(1+r)$ this proves the range $3/4\le t<1$ in dimension three of [Fryš and Kotrbatý, Conjecture 1.11](https://arxiv.org/pdf/2609.08612v2#page=5). At $t=1$ the original comparison is trivial: for $p\ge2$ the ambient volume vanishes for every body, so the tetrahedron characterization does not apply there. The general equal-weight case $t=1/2$ and the full conjecture are not settled here. The known mixed-volume equality criterion used for comparison is distinct from the assertion about the convex hull.

## Reproducible verification

The public package keeps the original `verification/` directory and also
provides `verification.zip`. The archive contains exactly the three original
files under that directory; its SHA-256 is
`ef507144861b5cb918ffb02631beea7ae2aedfa0e0f1d6afcb17fbd2f6c3aa73`.
It uses only the Python 3 standard library. From the package root, run

```powershell
python -B -X utf8 verification/check_s33.py
```

The script checks a finite inequality and includes positive and negative
controls. The general geometric argument remains in the manuscript; the
program does not replace it. [Verification notes](verification/README.md)
give the expected output and explain the certificate.

The manuscript and documentation are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Python
verification code is separately licensed under the
[MIT license](verification/LICENSE-CODE-MIT.txt).

OpenAI Codex assisted with research, verification and manuscript preparation.
Carptopus is the sole author and assumes responsibility for the mathematical
claims and final text. External mathematical review and formal peer review
are pending.
