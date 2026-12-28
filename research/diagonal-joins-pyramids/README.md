# Order reduction for diagonal joins: iterated pyramids and three-dimensional frusta

Carptopus · v0.1-beta · English preprint · Internally audited; external review pending

Public preprint v0.1-beta, 28 December 2026:
[Version DOI](https://doi.org/10.5281/zenodo.25719641) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25719640) ·
[First public package](https://github.com/Carptopus/MathExplore-Notes/tree/cbcb57d4682f648a82243801a0aff5d55bb8a6e6/research/diagonal-joins-pyramids).

[PDF](diagonal-joins-pyramids.pdf) · [LaTeX source](diagonal-joins-pyramids.tex) · [BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt)

## Can two measurements determine every order?

Choose $p$ points independently in a convex body $K$. In the same product space, allow one point of a second body $L$ to be repeated in all $p$ positions. Take the convex hull of these two sets of configurations and divide its volume by the volume of the product $K^p$. Call this ratio $T_p(K,L)$.

For a planar pair, $T_p$ never exceeds $T_1$. From dimension three onward this can fail even if $L$ is only a small enlargement of $K$. It can also fail for a reflection and rescaling about the centroid. These are counterexamples to order reduction, **not** to the simplex bound proposed in [Fryš–Kotrbatý, Conjecture 1.11](https://arxiv.org/html/2609.08612v2).

## Pyramids over a planar base

Start with any planar convex body, add a point outside its plane and take the convex hull. Repeat this construction as many times as desired, each time adding an apex outside the preceding affine hull. Write $n$ for the final dimension and $g$ for the centroid. At any fixed scale $r\ge 0$, set $R_p=T_p(K,(1+r)g-rK)$.

For this family, the first two orders determine every order:

$$
R_p=R_1-\frac{(2n-1)(p-1)}{np-1}(R_1-R_2).
$$

The paper determines exactly when the sequence is constant and when it strictly decreases. For example, take an ordinary three-dimensional cone with a circular base. The sequence is constant up to and including $r=3/5$ and strictly decreasing above it. For a tetrahedron it is constant at every scale.

The centroid satisfies the conjectured simplex bound at every order and weight for all these iterated pyramids. Equality **between orders** and equality **with the simplex bound** are different questions. For arbitrary pairs in dimension $n$, we also give a recovery formula using the first $n$ orders; this does not by itself certify inequalities at later orders.

## What changes when the apex is cut off?

For a three-dimensional frustum with parallel homothetic bases, the paper gives sharp equal-weight bounds both at the centroid and after optimizing the center. A triangular base attains each bound. If the smaller base has linear scale $9/20$ relative to the larger one, a triangular frustum forces different optimal heights at orders one and two. The same centroid can still satisfy the conjectured bound at both orders.

## Relation to the earlier paper

The [companion preprint](https://doi.org/10.5281/zenodo.25716918) covers **all** three-dimensional convex bodies for $r\ge3$ and proves stability there. Here the shape is restricted, but the pyramid comparison covers **all** dimensions $n\ge2$ and all weights. The application to frusta uses the earlier result for the large-scale range. The conjecture for arbitrary bodies at all weights is not settled by either paper.

The proofs are in the manuscript; no numerical certificate is required. To typeset the paper, compile the single source with Tectonic or run pdfLaTeX until references settle. The bibliography is embedded.

OpenAI Codex assisted with the research and writing. The author is responsible for the manuscript.
