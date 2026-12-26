"""All-pairs lower bound: one-sink transfer, local defects, infinite positive tails."""
import sys
from pathlib import Path
from functools import cache
from collections import Counter
from itertools import combinations
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CIRCULAR-CUBE-REVERSE-0001"))
from reverse_certificate import (HEAD, CONTACT, STEP, END, EXTRA, FOUR, FIVE,
                                 ZERO, edges, Q, BITS, guard, digits, formula,
                                 positive, check, propose)
from wrap_edges import TWO, THREE
if not __debug__:
    raise RuntimeError("Assertions required.")

P = 1+Q
A = 1+Q+Q**2


def qi(a):
    return (Q**a-1)//(Q-1)


@cache
def single(s, op):
    return [(t, k) for t, k in edges(s, op) if not t[3]]


def advance(x, ops):
    for op in ops:
        y = {}
        for s, a in x.items():
            for t, k in single(s, op):
                y[t] = y.get(t, 0)+(a << (BITS*k))
        x = y
    return x


@cache
def start(i):
    if i == 1:
        return advance({ZERO: 1}, CONTACT)
    assert i >= 2
    return advance({ZERO: 1}, HEAD+(STEP,)*(i-2))


@cache
def U(n, r):
    guard()
    d = n-r
    if r == 1:
        z = advance(start(1), (STEP,)*(n-7)+END)
    else:
        tail = {2: TWO, 3: THREE, 4: FOUR, 5: FIVE}.get(r, EXTRA+(STEP,)*(r-6)+END)
        z = advance(start(d-2 if r < 4 else d), tail)
    return sum(v for s, v in z.items() if s[4] == 1)


def ugrid():
    ss = set(start(4))
    for _ in range(20):
        more = ss | set(advance(dict.fromkeys(ss, 1), EXTRA)) | set(advance(dict.fromkeys(ss, 1), (STEP,)))
        assert len(more) < 1000
        if more == ss:
            break
        ss = more
    else:
        raise AssertionError("closure")
    right = {6: {s: sum(v for t, v in advance({s: 1}, END).items() if t[4] == 1) for s in ss}}
    for i in range(7, 32):
        right[i] = {s: sum(right[i-1][t] << (BITS*k) for t, k in single(s, STEP)) for s in ss}
    left = {i: advance(start(i), EXTRA) for i in range(8, 32)}
    return {(i, j): sum(a*right[j][s] for s, a in left[i].items())
            for i in left for j in range(8, 32)}


def words(b, c):
    for k in range(4):
        for extra in range(3):
            for j in range(k+1):
                for shape in combinations(range(2*k), extra):
                    left = ''.join('01'[i % 2]*(1+(i in shape)) for i in range(2*j))
                    right = ''.join('10'[i % 2]*(1+(i in shape)) for i in range(2*j, 2*k))
                    a = b-(left+right).count('1')
                    z = c-(left+right).count('0')
                    if a >= 2 and z >= 3:
                        yield '1'*a+left+'0'*z+right, a, a+len(left)+z


def cluster(b):
    c = 40
    n = b+c
    slope = offset = 0
    co = Counter()
    count = 0
    for w, end1, end0 in words(b, c):
        count += 1
        assert len(w) == n and w.count("1") == b
        h = w+w
        a = [h[i+1:i+3].count(w[i]) for i in range(n)]
        z = [int(h[i+3] == w[i]) for i in range(n)]
        need = {i for i in range(n-1) if not a[i] and z[i]}
        x = sum(2-a[i] for i in range(n) if w[i] == '1')
        p = a.count(2)
        special = [i for i in range(n) if a[i] != 2 or not z[i]]
        # Label a special position by the homogeneous block whose end
        # precedes it (including its last three sites).
        def group(i):
            if b < 40:
                return 0
            return int(end1-3 <= i < end0-3)

        def wt(*ix):
            if not need.issubset(ix) or (n-1 in ix and z[-1]):
                return 0
            l = x+sum(w[i] == '1' and not z[i] for i in ix)
            t = 2-len(ix)+sum(z[i] and a[i] == 2 for i in ix)
            u = p-t+sum(z[i] and a[i] == 1 for i in ix)
            assert 0 <= u-n+14 <= 16 and 0 <= t <= 2 and l <= 20
            return Q**l*P**(u-n+14)*A**t

        base = wt()
        slope += base
        for i in special:
            offset += 2*(wt(i)-base)
            for j in special:
                if i == j:
                    continue
                gap = (j-i) % n
                if group(i) == group(j):
                    assert min(gap, n-gap) <= 16
                    key = ('d', gap) if gap <= 16 else ('r', n-gap)
                else:
                    assert b == 40 and abs(gap-40) <= 16
                    key = ('c' if group(i) else 'b', gap-40)
                co[key] += wt(i, j)-wt(i)-wt(j)+base
    assert count <= 150
    print("representative b, words", b, count)
    return slope, offset, co


def meet(xs):
    polys = [digits(v) for v in xs]
    return sum(min(w[i] if i < len(w) else 0 for w in polys)*Q**i
               for i in range(max(map(len, polys))))


def lower(h):
    slope, off, co = cluster(h)

    def least(x, low=-100, high=100):
        return meet([0]+[v for (k, i), v in co.items() if k == x and low <= i <= high])

    for d in range(1, 9):
        l = off+(co['d', d] if d < 8 else least('d', 8))+least('r', 8)
        for a in ['b', 'c']:
            l += least(a, high=d-8 if d < 8 else 100)
        yield d, slope, l

def finite(n, d):
    # Sink-set inclusion-exclusion. No frontier representation is used.
    assert 8 <= n <= 16 and 1 <= d <= n//2
    es = [(i, (i+j) % n) for i in range(n) for j in (1, 2)]
    es.extend((i, (i+3) % n) for i in (0, d))
    full = (1 << n)-1
    ins = [sum(1 << u for u, v in es if v == i) for i in range(n)]
    outs = [sum(1 << v for u, v in es if u == i) for i in range(n)]

    @cache
    def counts(s):
        if not s:
            return 1, 0
        allv = one = 0

        def walk(left, removed, power, num):
            nonlocal allv, one
            while left:
                bit = left & -left
                left -= bit
                i = bit.bit_length()-1
                t = removed | bit
                k = power+(ins[i] & s).bit_count()
                a = counts(s ^ t)[0] << (BITS*k)
                if num % 2:
                    a = -a
                allv += a
                one += (num+1)*a
                walk(left & ~(ins[i] | outs[i]), t, k, num+1)
        walk(s, 0, 0, 0)
        return allv, one

    base = counts(full)[1]
    assert base == U(n, d)
    x = [0]*(n+1)
    for s in range(1, full):
        t = full ^ s
        v = counts(s)[1]*counts(t)[1]
        if v:
            x[s.bit_count()] += v << (BITS*sum((outs[i] & t).bit_count()
                                              for i in range(n) if s >> i & 1))
    for i in range(1, n//2+1):
        check(x[i]-base, digits(x[i]-base))
    counts.cache_clear()
    guard()


def corner():
    for n in range(10, 16):
        for d in range(1, n//2+1):
            finite(n, d)
    finite(16, 8)
    print("finite orders 10..15 all gaps, n=16 gap 8 control; PASS", guard())

def strip(w, first, roots):
    for a in roots:
        w = [x-(w[j-2] << (BITS*a) if j >= first+2 else 0) for j, x in enumerate(w)]
    return w


def verify(w, low, start, shift, count):
    for r in range(low, start):
        check(w[r], digits(w[r]))
    for r in (start, start+1):
        params = propose(w[r:r+12:2], shift+r)
        positive(params)
        for j in range(count):
            check(w[r+2*j], formula(params, j))


def majorant():
    full = ugrid()
    for d, r in [(8, 8), (9, 12), (31, 31)]:
        assert full[d, r] == U(d+r, r)
    v = {(d, r): U(d+r, 8)-x for (d, r), x in full.items()}
    for a in (1, 3):
        for p, t in [(0, 2), (2, 0)]:
            v = {(d, r): x-(v.get((d-p, r-t), 0) << (BITS*a)) for (d, r), x in v.items()}
    assert not any(v[8, j] for j in range(8, 32))
    for d in (9, 10, 11):
        w = strip([v.get((d, j), 0) for j in range(32)], 12, [1, 3])
        verify(w, 8, 16, d, 8)
    for a in (12, 13):
        for b in (12, 13):
            params = propose([v[a, b+2*j] for j in range(6)], a+b)
            positive(params)
            for i in range(10):
                for j in range(10):
                    check(v[a+2*i, b+2*j], formula(params, i+j))
    print("majorant 400 identities, 6 strips, d=8 zero; PASS")


def compare():
    for h in (5, 6, 7, 40):
        a = min(h, 8)
        for d, slope, l in lower(h):
            w = [0]*16+[(n*slope+l)*P**(n-14)*qi(a)*qi(n-a)-U(n, d)
                        for n in range(16, 46)]
            w = strip(strip(w, 16, [1, 2, 3]), 24, [1, 2, 3])
            verify(w, 16, 34, 0, 6)
    print("comparison: 32 lower bounds, 64 strips; PASS")
    try:
        check(w[34]+Q**6, digits(w[34]))
    except AssertionError as exc:
        assert str(exc) == "identity"
    else:
        raise AssertionError("mutation survived")
    print("mutation rejected; peak", guard())


if __name__ == "__main__":
    guard()
    if sys.argv[1] == "corner":
        corner()
    else:
        assert sys.argv[1] == "tail"
        majorant()
        compare()
