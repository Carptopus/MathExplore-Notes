# Exact certificate for the large mixed-volume regime

[check_s33.py](check_s33.py) contains both the rational parameters and the verifier. It is self-contained and uses only the Python 3 standard library. Run it from the directory containing the manuscript:

~~~text
python -B verification/check_s33.py
~~~

Expected output:

~~~text
classes 22 endpoints 106 worst (Fraction(-14051, 2686976), 2, 2, 0, [25, 62, 25, -75], Fraction(1, 4))
controls: constant, cap, missing class, invalid weight, failed sign: PASS
~~~

The script raises an exception if a check fails. Its filename is a stable identifier, not a reference to a section number. It does not sample convex bodies or verify the geometric part of the proof.

## Reading the data

The list `rows` has one entry for each of the 22 possible triples $(k,j,\ell)$ with $1\le k\le3$, $0\le j\le k$, $0\le\ell\le4-k$ and $j+\ell>0$. Here $k=|I|,\ j=|I\cap J|,\ \ell=|J\setminus I|$. Each block is $[100B,100w,100p,100T]$: the right endpoint, the common weight on the intersection, the weight on the rest of $J$, and the threshold, all scaled by 100. Here $p$ labels a weight in the code, not the order of the join. Each new class starts at zero; each new block starts where the previous one ended. The final endpoint is $14/25$. There are 53 blocks.

For the block ending at $B$, the verifier fixes a common lower bound $m$ for the four height parameters: the largest multiple of $1/1000$ in $[0,1/2]$ with $(1-m)^3\ge B$. It evaluates the positive-part integral by divided differences, including repeated knots. Each subtracted minimum is bounded **from below**:

- For $m\le u\le1/2$, the cap size $z=\min(1-u,1/2)$ stays at $1/2$; the linear cost is minimized at $u=m$.
- For $1/2\le u\le1$, use $z=1-u$. The code subdivides $[0,1/2]$ into 16 intervals and uses Bernstein coefficients of degree four to enclose the polynomial part. The maximum of two lower bounds is a lower bound for the maximum of the two functions.

For example, the first block for $(1,0,1)$ ends at $B=32/100$. At its left endpoint the nonzero weight is 1, the threshold is $-63/100$, and $m=79/250$. At $u=m$ one must use $z=1/2$, not $m$. The corresponding value of the cost plus cap term is $43883/49200$.

The two endpoints suffice by convexity of the expression **before** replacing the minima by their certified bounds, with the block parameters held fixed; the manuscript gives the argument. Thus 106 checks suffice. The largest certified upper bound is $-14051/2686976$ at the right endpoint of $[1/5,1/4]$ for $(2,2,0)$.

The two positive controls evaluate a constant and a single cap. The three negative controls remove a class, supply an inadmissible weight, and force a sign failure. Each must be rejected for the intended reason.

The verification code is distributed under the [MIT license](LICENSE-CODE-MIT.txt).
