# Prescribed prefixes of flip sequences

Carptopus · v0.1.1-beta · 27 December 2026

English preprint. Internally audited; external mathematical review and formal
peer review pending.

Public preprint v0.1.1-beta, 27 December 2026:
[version DOI](https://doi.org/10.5281/zenodo.25674398) ·
[concept DOI](https://doi.org/10.5281/zenodo.25674149) ·
[GitHub package](https://github.com/Carptopus/MathExplore-Notes/tree/7e7852b4e8455eb0948e9c915030c4ea80a42e1e/research/flip-graph-prefixes).

[PDF](flip-graph-prefixes.pdf) · [LaTeX source](flip-graph-prefixes.tex) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

## Version history

- **v0.1.1-beta (current).** Erratum release correcting the numerical
  comparison in the \(k=5\), \(q=1\), \(a_1=1\) example from \(4\ge6\) to
  \(4\ge10\), together with the manuscript version label. The contradiction
  remains valid and the theorem, bounds, constructions and conclusions are
  unchanged.
- **v0.1-beta (superseded).** Initial public release,
  [version DOI](https://doi.org/10.5281/zenodo.25674150). Its original
  manuscript files remain preserved in the Zenodo version history.

## The prefix problem

In a flip colouring of a finite simple graph, each vertex sees the same
positive colour degrees \(a_1<\cdots<a_k\). The numbers of edges of
successive colours in every closed neighbourhood are strictly decreasing:

\[
e_1[v]>e_2[v]>\cdots>e_k[v].
\]

For fixed \(k\ge4\), \(1\le q<k\), and an increasing positive prefix
\(a_1,\ldots,a_q\), the paper asks whether this prefix can be extended to a
flip sequence whose last entry \(a_k\) is arbitrarily large. The tail
\(a_{q+1},\ldots,a_k\) may depend on the desired lower bound for \(a_k\).

**The complete criterion.** A prescribed prefix is feasible if and only if

\[
(k-3q)a_1\ge2
\]

and it is not one of the following three exceptions:

| Colours | Prefix length | Infeasible prefix |
|---:|---:|---|
| 4 | 1 | \((2)\) |
| 5 | 1 | \((1)\) |
| 8 | 2 | \((1,2)\) |

The exceptions remain infeasible even though they meet the numerical
threshold. For example, for \(k=8\) the comparison prefix \((1,3)\) is
feasible. In every feasible case all tail degrees can grow simultaneously,
with neighbourhood counts constant across vertices. These tail degrees are
chosen by the construction; the theorem does not prescribe an arbitrary
complete tail sequence or minimize the order of a realizing graph.

Two consequences are the maximum feasible prefix length

\[
q(k)=\left\lfloor\frac{k-1}{3}\right\rfloor
\]

in BCC30 Problem 30.17, and an exact formula for the minimum first entry at
fixed length. For \(q=1\) the minima for \(k=4,5,\ge6\) are respectively
\(3,2,1\). For \(q\ge2\) and \(k>3q\), the minimum is \(2\) when
\(k=3q+1\), and \(1\) otherwise; in particular, the \(k=8\) exception
excludes \((1,2)\) but not \((1,3)\).

## Proof and scope

The necessity argument uses triangle counts in the prefix colours to obtain
the inequality. The constructions cover the strict range and the equality
boundary separately. At equality they use small coloured Cayley graphs,
including a sixteen-vertex base graph for the eleven-colour prefix
\((1,2,3)\), together with an integer allocation of cross edges. A
degree-bounded allocation lemma makes both inventories grow along the same
parameter in the applications. These are arbitrary-parameter arguments; no
computer search or computational certificate is required for the general
theorems.

## Relation to earlier work

Caro, Lauri, Mifsud, Yuster and Zarb proved that \(a_1\) can be held fixed
while \(a_k\) grows. Their length question fixes the last entry of the
prefix, whereas the BCC30 formulation fixes the whole prefix. For a fixed
last prefix entry only finitely many prefixes are possible, so the two
unboundedness questions are equivalent.

Earlier constructions already imply existence of some feasible prefix when
\(k>3q\), and Mifsud's extension lemma gives a sufficient condition for a
specified prefix from a suitable fixed base. Earlier results also establish
the \(q=1\) minima discussed above. The increment here is the individual
classification of every prescribed prefix, especially the strict
equality cases, together with the maximum-length and minimum-first-entry
consequences. The paper makes no worldwide-priority claim. External
mathematical review and formal peer review are pending.

## Reproduction and license

Run `tectonic flip-graph-prefixes.tex` in this directory. The bibliography is
included in the source. [SHA256SUMS.txt](SHA256SUMS.txt) records the frozen
PDF and LaTeX source; rebuilding in a different environment is not required
to be byte-identical.

The manuscript and documentation are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

OpenAI Codex assisted with mathematical exploration, proof checking and
manuscript preparation. Carptopus is the sole author and assumes
responsibility for the mathematical claims and final text.
