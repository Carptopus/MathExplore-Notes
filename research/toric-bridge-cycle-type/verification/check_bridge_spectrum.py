"""Bounded independent regressions: absolute-label toggles vs S11, stdlib."""
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial, gcd, lcm


def cycles(states, step):
    seen, hist = set(), Counter()
    for start in states:
        if start in seen:
            continue
        p, n = start, 0
        while p not in seen:
            seen.add(p)
            p = step(p)
            n += 1
        assert start == p
        hist[n] += 1
    return hist


def adj(edges, u, v):
    return (min(u, v), max(u, v)) in edges


def bare(k, edges):
    def sweep(p):
        h, *slots = p
        for j, x in enumerate(slots):
            if adj(edges, h, x):
                h, slots[j] = x, h
        return (h, *slots)
    raw = cycles(permutations(range(k)), sweep)
    assert all(i % k == 0 for i in raw)
    return {i//k: v for i, v in raw.items()}


def joined(a, left, s, right, endpoint):
    n = a+s
    assert 2 <= n <= 8
    edges = left | {(i+a, j+a) for i,j in right} | {(endpoint, a)}
    expected, bad = Counter(), Counter()
    for r, x in bare(a,left).items():
        for t, y in bare(s,right).items():
            key=n*(n-1)*lcm(r,t)
            expected[key] += n*comb(n-2,a-1)*gcd(r,t)*x*y
            bad[key] += n*comb(n-2,a-1)*x*y
    # Orbit histogram of F^n at pointer 0 via literal label swaps.
    # Each F orbit of length L contributes one cycle of length L/n here.
    def full(p):
        p = list(p)
        for i in range(n):
            j=(i+1)%n
            if not adj(edges,p[i],p[j]):
                p[i],p[j]=p[j],p[i]
        return tuple(p)
    actual = {n*k:v for k,v in cycles(permutations(range(n)),full).items()}
    assert actual == expected, (actual, expected)
    assert sum(k*v for k,v in actual.items()) == n*factorial(n)
    print(a,s,endpoint,sorted(actual.items()),'omit_gcd_detected',actual!=bad)
    return actual != bad


if __name__ == '__main__':
    diamond=set(combinations(range(4),2))-{(1,3)}
    square={(0,1),(1,2),(2,3),(0,3)}
    joined(1,set(),1,set(),0)
    joined(4,diamond,1,set(),1)
    joined(4,square,2,{(0,1)},2)
    assert joined(4,diamond,4,diamond,0)
    assert joined(4,diamond,4,diamond,1)
