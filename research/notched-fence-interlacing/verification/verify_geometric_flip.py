"""Exact D6 tagged-flip witness with principal coefficients based at T."""
from itertools import permutations
from math import prod

from sympy import Poly, ZZ, symbols


def mutate(b, k):
    return [[-x if i == k or j == k else
             x + max(b[i][k], 0) * max(b[k][j], 0)
             - max(-b[i][k], 0) * max(-b[k][j], 0)
             for j, x in enumerate(row)] for i, row in enumerate(b)]


def ranks(f):
    degrees = [0] * (f.total_degree() + 1)
    for exps, c in f.terms():
        degrees[sum(exps)] += c
    return tuple(degrees)


def inequalities(r):
    n = len(r) - 2
    return all(r[i] <= r[n-i] and r[n+1-i] <= r[i+1]
               for i in range((n-1)//2+1))


def run(sign):
    d = 6
    star = [[sign * (int(j == (i+1) % d) - int(i == (j+1) % d))
             for j in range(d)] for i in range(d)]
    b = star
    for k in (1, 2, 3):
        b = mutate(b, k)
    b += [[int(i == j) for j in range(d)] for i in range(d)]
    ys = symbols('y0:6')
    one = Poly(1, *ys, domain=ZZ)
    x = [one] * d + [Poly(y, *ys, domain=ZZ) for y in ys]
    for t, k in enumerate((3, 2, 1, 2, 3, 4, 5, 0), 1):
        def term(s):
            return prod((x[i]**(s*row[k]) for i, row in enumerate(b)
                         if s*row[k] > 0), start=one)
        x[k] = (term(1) + term(-1)).exquo(x[k])
        b = mutate(b, k)
        print(sign, t, k, ranks(x[k]))
        if t == 3:
            assert b[:d] == star and inequalities(ranks(x[k]))
    return x[0]


if __name__ == '__main__':
    f, dual = run(1), run(-1)
    r = (1, 2, 3, 2, 2, 1, 1)
    assert ranks(f) == r and ranks(dual) == r[::-1]
    assert not inequalities(r) and not inequalities(r[::-1])
    # Stronger than the q-specialization: match every monomial to an ideal.
    edges = ((0, 1), (1, 2), (2, 3), (4, 3), (5, 4), (5, 2))
    assert all(c == 1 and max(e) <= 1 for e, c in f.terms())
    observed = {sum(v << i for i, v in enumerate(e)) for e, _ in f.terms()}
    maps = [p for p in permutations(range(6)) if
            {m for m in range(64) if all(not (m >> p[v] & 1) or m >> p[u] & 1
                                          for u, v in edges)} == observed]
    print('v1,...,v6 -> coefficient labels:', maps)
    print('support:', sorted(observed))
    assert maps
