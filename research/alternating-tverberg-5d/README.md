# Alternating Tverberg partitions in dimension five with six or more parts

Carptopus · v0.1-beta · English preprint · Computer-assisted proof · External review pending

Public preprint v0.1-beta, 29 December 2026:
[Version DOI](https://doi.org/10.5281/zenodo.25727011) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25727010) ·
[First public package](https://github.com/Carptopus/MathExplore-Notes/tree/6825b6c1b861757b5bcb0d2bfe2418ff71d07a07/research/alternating-tverberg-5d).

[Paper](alternating-tverberg-5d.pdf) · [LaTeX](alternating-tverberg-5d.tex) · [BibTeX](CITATION.bib) · [Checksums](SHA256SUMS.txt) · [License](LICENSE.md)

## Why 45 points?

Take an ordered list of points in five dimensions such that every six points, in their given order, have the same nonzero orientation. Colour the points 1, 2, 3, 4, 5, 6, then repeat. How many points force the six convex hulls to have a point in common?

The answer is **45**. With 44 points, the intersection can be empty even if all points lie on the moment curve. With 45 points, every such list works. [Roldán-Pensado, Theorem 4 and Section 5](https://arxiv.org/html/2612.40327v1#S5) gave bounds of 41 and 46 for this case.

More generally, cycle through $r\ge 6$ colours. Keep the original colours when deleting points. The smallest length guaranteeing a common point after **every** deletion of at most $t$ points is

$$
c_t(5,r)=r(t+8)-3,\qquad t=0,1,2,\ldots.
$$

The common point may depend on the deletion. The threshold is the same if the input is restricted to the moment curve. For example, with six colours and one possible deletion, the threshold is 51. This is a statement about a **prescribed partition** of an order-type homogeneous sequence, not about finding some partition of arbitrary points. It does not determine the four- or five-colour thresholds in dimension five.

## What to verify

The lower bound uses six polynomials summing to zero. Each is positive on the points assigned to its colour. The paper gives the integer coefficients and the ordered centres of ten small clusters. The [Python check](verify44.py) uses only integer arithmetic; no choice of floating-point coordinates is needed.

For the upper bound, a hypothetical separating family of affine functions would have to obey both sign-change bounds and comparisons between ratios of their values. The [C++ verifier](verify45.cpp) enumerates compressed possibilities. Sign propagation alone leaves 36 tables. In each, a cycle of comparisons containing a strict inequality rules out a real realization. The paper proves the compression, the pruning rules and the reduction from general $r,t$ to the six-colour case. The computation is needed for the upper bound.

### Reproduce the finite checks

In this directory, using Python 3.6 or later and GCC with C++17 support (tested with g++ 15.2):

```sh
python3 -B verify44.py
g++ -std=c++17 -O2 -Wall -Wextra verify45.cpp -o verify45
./verify45
```

On Windows use your Python 3 interpreter and run `.\verify45.exe`. No external solver, data download or Python package is required. The Python program must exit successfully and print ten positive scaled minima. It also rejects a cyclic shift of the rows and a reversal of coefficient order.

The C++ program must print `controls ok`, finish all six rows below with `unresolved=0` and exit with status 0. The output also reports recursion calls. A timeout, an exception, or any missing row is inconclusive.

| Clusters | Memoized states | Complete tables | After sign propagation | Unresolved |
|---:|---:|---:|---:|---:|
| 9 | 9 | 0 | 0 | 0 |
| 10 | 1566 | 99 | 0 | 0 |
| 11 | 6415 | 1253 | 0 | 0 |
| 12 | 9181 | 5151 | 28 | 0 |
| 13 | 9288 | 5612 | 8 | 0 |
| 14 | 6883 | 1218 | 0 | 0 |

The verifier uses GCC bit-counting builtins. It checks limits on elapsed time (150 seconds) and memo size (75,000 entries) at resource checkpoints, and stops above 150,000 complete tables per cluster count. These limits are safeguards, not proof rules.

## Version and scope

The first preprint combines the 44-point certificate, the exclusion at 45 points and the exact formula for all $r\ge 6$ and all tolerances in dimension five. The work was internally checked, not externally peer reviewed. OpenAI Codex assisted with research, verification code and writing; Carptopus is responsible for the work.
