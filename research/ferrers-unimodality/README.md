# Eventual unimodality of ordinary and strict partitions in Ferrers shapes

Carptopus · v0.1-beta · 28 December 2026

English preprint. Internally audited; external mathematical review and formal
peer review pending.

Public preprint v0.1-beta, 28 December 2026:
[Version DOI](https://doi.org/10.5281/zenodo.25703467) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25703466) ·
[First public package](https://github.com/Carptopus/MathExplore-Notes/tree/24eb0ae87b8170101edd0dc43320bdb88cd11b5d/research/ferrers-unimodality).

[PDF](ferrers-unimodality.pdf) · [LaTeX source](ferrers-unimodality.tex) ·
[BibTeX](CITATION.bib) · [SHA-256 checksums](SHA256SUMS.txt) · [License](LICENSE.md)

## The problem

An *ordinary shape* is an integer partition
$\lambda_1\ge\cdots\ge\lambda_b>0$; a *strict shape* has
$\lambda_1>\cdots>\lambda_b>0$. A subpartition $\mu\subseteq\lambda$
satisfies $\mu_i\le\lambda_i$ in every row and has the same type as its bound:
positive parts are weakly decreasing in the ordinary case and strictly
decreasing in the strict case. We pad by zeros, allow fewer rows than the
bound, and include the empty partition. The rank of $\mu$ is its size
$|\mu|=\sum_i\mu_i$.

Let $a_n(\lambda)$ count the rank-$n$ subpartitions of $\lambda$. The
generating polynomial is denoted $G_\lambda$ in the ordinary case and
$F_\lambda$ in the strict case; set $e=0$ and $e=1$ for the two types. The
rank sequence is *unimodal* if it first weakly increases and then weakly
decreases, with plateaus allowed. With $D_n=a_n-a_{n-1}$, this is equivalent
to the absence of a negative $D_p$ followed later by a positive $D_q$ with
$p<q$; zeros may occur between unequal signs.

For a small illustration, the shape $\lambda=(3,2,1)$ has ordinary rank
counts $1,1,2,3,3,3,1$ at ranks $0,\ldots,6$, and strict rank counts
$1,1,1,2,1,1,1$; both sequences are unimodal. Not every shape behaves this
way: the ordinary four-row shape $(38,30,4,4)$ has counts $256,255,256$ at
ranks $44,45,46$, a valley.

## Main results

**A long third row.** For each fixed $b\ge5$ there is an integer $M_b$ such
that every ordinary or strict shape with exactly $b$ rows and
$\lambda_3\ge M_b$ has a unimodal rank sequence. No restriction is imposed
on the ratio $\lambda_3/\lambda_1$, and rows $4,\ldots,b$ have no additional
length requirement beyond legality.

**The fixed-tail criterion.** Write the tail as
$\theta=(\lambda_3,\ldots,\lambda_b)$, and put $S=|\theta|$ and
$L=\theta_1$. For a subpartition $\nu\subseteq\theta$, set $w=|\nu|$ and
$a=\nu_1+e\,\mathbf 1_{\{\nu_1>0\}}$. Define
$$
K(j)=\#\{\nu:w+a\le j\},\qquad
T(t)=\#\{\nu:w\ge t,\ w\equiv t\pmod 2\}.
$$
Call $\theta$ *obstructed* if some integers $1\le j\le S+L$ and
$-1\le t\le S-1$ satisfy
$$
T(t)<K(j-1)\le K(j)<T(t+1).
$$
For a fixed $b\ge5$ and fixed type, the following are equivalent: (i) for all
sufficiently large first rows $N$, every $b$-row shape with first row $N$ has
a unimodal rank sequence; (ii) no legal $(b-2)$-row tail is obstructed. For
each fixed $b$ and type only finitely many tails can be obstructed, and any
single obstructed tail gives counterexamples with infinitely many distinct
first rows. The cutoff in the two-rank test accounts for the upper bound on
the second row.

**Five rows.** There exists an integer $N_5$ such that every ordinary or
strict five-row shape with first row $N\ge N_5$ has a unimodal rank sequence.
More explicitly, a shape $(N,X,A,B,C)$ of either type is unimodal if
$N\ge4(A+B+C)+6$. Neither $N_5$ nor the general threshold $M_b$ is evaluated
in the paper; the shape-dependent condition is not a value of $N_5$.

**Explicit five-row regions.** Suppose $(N,X,A,B,C)$ is of either type,
$N\ge5$ and $C>0$. Put $d_+=\max(0,X+A+B+C-N-1+e)$. Each of the following
conditions is sufficient for unimodality:
$$
N\ge3A+B+C+3e-1,
$$
or
$$
A\ge5B+2C+4e+1,\qquad X\ge7B+3C+7e+2,
$$
or
$$
B\ge2(A-B)+7d_++6e.
$$
For example, an ordinary shape $(N,X,A,B,C)$ with
$N\ge3A+B+C-1$ is unimodal, and the corresponding strict condition is
$N\ge3A+B+C+2$. Failure of these conditions does not imply that the rank
sequence is not unimodal.

For instance, consider the seven-row shape $(m^2,m^2-1,m,4,3,2,1)$. Its
third row is asymptotically much shorter than its first row and its last
four rows do not grow, yet the long-third-row theorem guarantees
unimodality for all sufficiently large $m$, without identifying a starting
value. For the five-row shape $(100,99,30,8,3)$, the first explicit region
requires $3\cdot30+8+3-1=100$ for the ordinary type, so the condition is
met exactly; the corresponding strict threshold is $103$. This does not show
that the strict rank sequence of the original shape has a valley; it only
means that this region does not decide it.

## Proof and scope

The argument starts from the first-row pairing. At rank $n\ge2$, partitions
outside the image of the increment injection have first row $\mu_2+e$, so
with $h_m$ counting lower subpartitions of weight
$2\mu_2+\mu_3+\cdots+\mu_b=m$ and $k_i$ counting lower subpartitions by
ordinary size $i$, the first differences satisfy
$D_n=h_{n-e}-k_{n-1-N}$. The second-row capacity enters through the finite
cutoff in the tail counts $K$ and $T$. Fixed-row eventual unimodality is then
equivalent to excluding a two-rank obstruction on the tail. For five rows
the tail has three rows, and the paper rules out every such obstruction using
three-row difference control; the explicit five-row regions are obtained by
combining three-row estimates with end-range bounds.

These are arbitrary-parameter arguments. The general proofs do not rely on
numerical scanning, enumeration certificates or external data. The paper
includes the empty partition and short shapes, and treats both types
together. The result does not settle all five-row shapes with small first
row, the fixed-row question for $b\ge6$ with bounded third row, or the full
Conjecture 13 of Zbarsky. It does not evaluate $M_b$ or $N_5$. The four-row
counterexamples in the paper address the two first-row-at-least-half
corollaries in version 4 of Zbarsky's preprint, not Conjecture 13.

## Relation to earlier work

Zbarsky ([arXiv:1408.3895v4](https://arxiv.org/pdf/1408.3895v4), Section 7)
states the stronger Conjecture 13, which remains open here. Theorems 10 and
12 of the same version give ordinary five-row results under restrictions and
ordinary fixed-row near-rectangular results; the fixed-row large-size theorem
here includes the corresponding ordinary regimes when their third row tends
to infinity, and uses the difference expansions in Equations (2)--(5) of
that version. The corollaries at page 4 of version 4 are discussed there; the
journal version was not compared, and no conclusion is extrapolated to it.

For comparison, Stanton
([author's PDF, Theorem 7](https://www-users.cse.umn.edu/~stant001/PAPERS/unim.pdf#page=7))
proved ordinary three-row unimodality and exhibited four-row failures; Stanley
and Zanello
([arXiv:1305.6083v3, Theorem 3.6](https://arxiv.org/pdf/1305.6083v3#page=9))
proved strict three-row unimodality. Special staircase results appear in
Alpoge ([arXiv:1308.2358](https://arxiv.org/abs/1308.2358)); the ordinary
staircase family in Jandhyala
([author's version 1](https://hexagonmath.org/pdf/2612.02572v1)) has growing
row count.

Wagner's dissertation
([official abstract](https://digitalcommons.mtu.edu/etdr/1175/)) reports some
infinite families of ordinary five- and six-row shapes in Chapter 3; only
the official abstract was checked, so the precise overlap is undetermined.
The archived metadata abstract of He
([DataCite abstract, concept DOI 10.5281/zenodo.24794422](https://api.datacite.org/dois/10.5281/zenodo.24794422))
claims the strict fixed-row near-rectangular case, corresponding to
Conjecture 15 of Zbarsky's preprint; the associated version record was
removed and the full proof was not checked. No priority is claimed for that
case, and the paper makes no worldwide-priority claim. External mathematical
review and formal peer review are pending.

## Reproduction and license

Run `tectonic ferrers-unimodality.tex` in this directory. The bibliography is
included in the source, and no programs, enumeration tables or network
services are required. [SHA256SUMS.txt](SHA256SUMS.txt) records the frozen PDF
and LaTeX source; rebuilding in a different environment is not required to be
byte-identical.

The manuscript and documentation are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

OpenAI Codex assisted with research, writing, and checking this work.
Carptopus is the sole author and is responsible for the mathematical claims,
proofs and text. Codex is not an author or responsible author. External
mathematical review and formal peer review are pending.

## Version history

- **v0.1-beta (current).** Initial public release: the fixed-tail criterion,
  eventual unimodality for every fixed row count with sufficiently long third
  row, the five-row eventual theorem, three explicit five-row sufficient
  regions, and four-row counterexamples to the two first-row-at-least-half
  corollaries in version 4 of Zbarsky's preprint.
