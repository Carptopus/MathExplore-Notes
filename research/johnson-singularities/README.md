# Corners and log-periodic asymptotics for single intersections among triples

Carptopus · 2027-01-02 · v0.1-beta · English preprint · Internally audited; external review pending

Public preprint v0.1-beta, 2 January 2027:
[Version DOI](https://doi.org/10.5281/zenodo.25893070) ·
[Concept DOI](https://doi.org/10.5281/zenodo.25893069) ·
[Public package](https://github.com/Carptopus/MathExplore-Notes/tree/413dcf2675ac97add6c22005c8de0075d4207cbc/research/johnson-singularities).

[PDF](johnson-singularities.pdf) · [TeX source](johnson-singularities.tex) ·
[BibTeX](CITATION.bib)

## The question and main results

For $\ell\sim cn^2$ distinct triples on $n$ points and fixed $c>0$, this
paper studies the minimum number $\rho(n,\ell)$ of unordered pairs of
triples that meet in exactly one point. The preceding paper,
[The minimum number of single intersections among quadratically many
triples](https://doi.org/10.5281/zenodo.25891391), determines the leading
coefficient $f(c)$ at every fixed quadratic density. The present paper
studies the shape of that limiting curve around the central quadratic
interval in each half-unit of density.

**Theorem 1.1.**

1. At both endpoints of every central quadratic interval, the limiting
   minimum has accumulating corners.
2. After subtracting the quadratic continuation beyond an endpoint and
   dividing by the cube of the distance to that endpoint, the remaining
   excess has a nonconstant periodic profile in a logarithmic coordinate.
   The two endpoints of the first layer do not have the same profile.
3. At the first-layer left endpoint, every sufficiently deep geometric gap
   between successive contacts contains exactly one corner. The paper
   locates the limiting phase and estimates the jump in slope.

The statements are about departure from the central quadratic. They do
not claim uniqueness of corners in every capacity layer or termination of
every optimal path in the evaluation recursion. The Peano-type statement
concerns approximation at an endpoint, not ordinary third derivatives.

## Scope and relation to earlier work

The previous paper supplies the all-density value and the staircase and
peeling results used here. This paper analyses the local corrections that
were not part of that leading-coefficient theorem. Its verification script
checks finite rational enclosures and control cases; the infinite-range
statements are established by the arguments in the manuscript. No claim
of global priority or of external peer review is made.

## Frozen files and reproduction

The package contains the frozen 24-page PDF, four self-contained TeX
sources and the verification script. The exact files are:

- `johnson-singularities.pdf` — 196506 bytes, SHA-256
  `D38159031DF5AA9401C101063A5E41785EA5D9E5FF6F406FFC900640369FBD94`.
- `johnson-singularities.tex` — 22882 bytes, SHA-256
  `72926CABBF2F0C191B16D0EE484EECAD3CAEEFB862D293EBBC1C367060FF1D26`.
- `contacts.tex` — 15702 bytes, SHA-256
  `56C7669B94DA052D3D743F59246086A630A45C8A9A6192246BB5378CF9D282F5`.
- `profiles.tex` — 16478 bytes, SHA-256
  `5A1CDF04D102FB1F8772310D38866D7349E82393D2079ACB6B5D37492B7C7B84`.
- `one-row.tex` — 21027 bytes, SHA-256
  `B9A749148CA4A885C84AF68A001DDAB9EEEEA3D6A17A436E2B236960811CB713`.
- `phase_guard.py` — 3638 bytes, SHA-256
  `9BA5E1EBB5C3E7CFD5DBEA96CE8A0356510C7D5F03665DC4A5070213D80D2491`.

Keep all four `.tex` files in the same directory and compile the main file
`johnson-singularities.tex`. Tectonic 0.17.0 produced the deposited PDF
without unresolved references or layout warnings. The tested source run
is

```text
tectonic johnson-singularities.tex
```

The verification script uses only the Python standard library. From this
directory, with assertions enabled, run

```text
python -B -X utf8 phase_guard.py
```

It checks 15 closed rational intervals and five calibration points and
prints the control results. Its negative control only tests an incorrect
square-root interval; it is not a fault-injection test of the full
recursion and cannot replace the analytic proof. The TeX sources and PDF
were frozen before public release and are unchanged by DOI backfill.

## License, use and AI assistance

The public package—including the PDF, TeX sources, verification script,
documentation and citation information—is licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
It may be shared and adapted for any purpose with appropriate attribution,
a link to the license and an indication of changes; no warranty is given.

OpenAI Codex assisted with the research, derivation and checking of the
arguments, preparation and checking of code, and drafting of the English
manuscript. Carptopus is the sole author. This preprint has not undergone
external peer review.

## Version history

- **v0.1-beta (current).** Public preprint, 2 January 2027. Establishes
  accumulating corners at both ends of every central quadratic interval,
  a nonconstant third-order log-periodic profile, and uniqueness of the
  corner in each sufficiently deep gap at the first-layer left endpoint.
