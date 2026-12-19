"""Finite checks for The weak saturation number of the cube in complete graphs.

Run with Python 3.10+ (standard library only). The inequalities and the
arguments that dispose of the surviving rows are proved in the paper.
"""
from fractions import Fraction


def require(ok, message):
    if not ok:
        raise ValueError(message)


def echelon(rows):
    """Rank and signed pivot product by rational row operations."""
    a = [list(map(Fraction, row)) for row in rows]
    rank, sign_pivots = 0, 1
    for j in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        if pivot != rank:
            a[rank], a[pivot] = a[pivot], a[rank]
            sign_pivots *= -1
        sign_pivots *= a[rank][j]
        row = [x / a[rank][j] for x in a[rank]]
        for i in range(rank + 1, len(a)):
            a[i] = [x - a[i][j] * y for x, y in zip(a[i], row)]
        rank += 1
    return rank, sign_pivots


def generators(t, flip=False):
    x, y = (1, t, t*t), (1, t, t**3)
    for z in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        for (a, b, c), (d, e, f), s in ((x, z, 1), (z, y, -1)):
            yield [(-1 if flip else 1)*i*j for i in (a,b,c) for j in (d,e,f)] + [
                s*(a*e-b*d), s*(b*e-c*d), s*(c*e-a*f)]


def linear_checks():
    rows = [list(map(int, line.split())) for line in """
12 4 0 8   1008 24 0 288   9900 60 0 1800
-14 -3 0 -12   -444 -7 0 -168   -2730 -11 0 -660
2 0 0 3   12 0 0 7   30 0 0 11
-18 -3 4 -12   -588 -7 24 -168   -3630 -11 60 -660
21 2 -3 14   259 2 -7 74   1001 2 -11 182
-3 0 0 -2   -7 0 0 -2   -11 0 0 -2
6 0 -3 4   84 0 -7 24   330 0 -11 60
-7 0 2 -3   -37 0 2 -7   -91 0 2 -11
1 0 0 0   1 0 0 0   1 0 0 0
0 1 0 0   0 1 0 0   0 1 0 0
0 0 1 0   0 0 1 0   0 0 1 0
0 0 0 1   0 0 0 1   0 0 0 1
""".strip().splitlines()]
    require(len(rows) == 12 and all(len(r) == 12 for r in rows), "matrix size")
    require(echelon(rows) == (12, 2**25), "matching determinant")
    cols = list(zip(*rows))
    tests = []
    for block, i in enumerate((1, 3, 5)):
        constraints = [*generators(i), *generators(i+1, True)]
        require(echelon(constraints)[0] == 8, "pair span")
        for col in cols[4*block:4*block+4]:
            tests.extend(sum(a*b for a,b in zip(col, g)) for g in constraints)
    require(len(tests) == 144 and not any(tests), "orthogonality")
    require(echelon([*generators(1), *generators(2), *generators(3, True)])[0] == 11,
            "three-space span")
    rows[0][0] += 1
    require(any(sum(a*b for a,b in zip(g, (r[0] for r in rows)))
                for g in generators(1)), "perturbation not detected")
    print("Matching determinant 2^25, 144 inner products, three-space rank 11")


# Relative sparsity. c = 9 in type I and 2 in type II.
def possibilities(star=True, slack=0):
    hits = []
    for c in (9, 2):
        # The second filter implies 2(Z+z+h) <= 18+c+[II]; also 2w <= 18+c.
        for Z in range(16):
            for h in range(int(Z > 0), 15):
                for z in range(16-Z):
                    n = Z+z
                    if n < (6 if c == 9 else 5):
                        continue
                    cap = n*n//4 if c == 9 else n-1+(n-1)**2//4
                    if star and c == 9 and h == 1 and Z >= 4 and 2*(Z-1) > n:
                        cap = (Z-1)*(z+1)
                    g = max(0, 2*z-int(c == 2))
                    i = min(2, z//2) if c == 9 else 0
                    for w in range(15):
                        lo = max(3*w+(g+1)//2, 6*w-w*(w-1)//2+max(0,g-i-2*w))
                        hi = 2*w+(12+c+cap-z-4*Z-3*h)//3
                        for F in range(lo,hi+1):
                            if max(2*w,g,F-2*w)+2*Z+2*h-2*int(F>0) <= 16+c+slack:
                                hits.append((c,Z,h,z,w,F))
    return hits


def two_cubes():
    """Output (type, V, k, H, number of singletons, edge cap)."""
    for kind, c, limit in (("I", 9, 5), ("II", 2, 4)):
        for V in range(11, 14):
            for k in range(limit+1):
                v = V-k
                if v > 11:
                    continue
                cap = k*k//4 if c == 9 else max(0, k-1+(k-1)**2//4)
                for H in range(k, min(2*k, 8)+1):
                    A = 2*v-16+H
                    if A > 5:
                        continue
                    free = min(4, cap, H//2 + (c == 2))
                    edges = (7*v+c)//4 + 2 + free
                    if edges >= (22 if V == 13 else 20):
                        yield kind, V, k, H, A, edges


if __name__ == "__main__":
    linear_checks()
    cases = possibilities()
    require(cases == [(9,4,1,2,0,3), (9,6,2,0,0,0), (9,10,2,0,0,0)],
            "relative sparsity rows")
    require((9,6,1,0,0,0) in possibilities(star=False), "star control")
    require((9,11,2,0,0,0) in possibilities(slack=1), "slack control")
    print("Relative sparsity (c,Z,h,z,w,F):", cases)
    table = list(two_cubes())
    require(table == [
        ("I",11,1,1,5,21), ("I",11,2,2,4,21), ("I",11,2,3,5,21),
        ("I",11,3,4,4,20), ("I",11,3,5,5,20), ("I",12,3,3,5,21),
        ("I",12,4,4,4,20), ("I",12,4,5,5,20),
        ("II",11,1,1,5,20), ("II",12,3,3,5,20)], "two-cube rows")
    print("Two cubes (type,V,k,H,A,edge cap):", *table, sep="\n")
    print("PASS (finite checks only)")
