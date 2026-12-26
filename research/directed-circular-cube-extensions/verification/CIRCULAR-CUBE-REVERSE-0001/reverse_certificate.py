"""Exact initial windows and cyclic-vector identities for the unmodified graph."""
import sys
from functools import cache
from itertools import accumulate, permutations
from math import comb
from pathlib import Path
from time import monotonic

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CIRCULAR-CUBE-TWO-CHORD"))
from mixed_projected_transfer import ZERO, edges, kernel, apply, terminal

if not __debug__:
    raise RuntimeError("Assertions are required.")
START = monotonic()
BITS = 300
Q = 1 << BITS


def guard():
    if monotonic() - START > 90:
        raise TimeoutError("90 second verification budget")
    if sys.platform == "win32":
        import ctypes as c
        # PROCESS_MEMORY_COUNTERS: cb, PageFaultCount, then eight SIZE_T fields.
        data = (c.c_size_t * 10)()
        c.cast(data, c.POINTER(c.c_uint32))[0] = c.sizeof(data)
        size = 8 + 8 * c.sizeof(c.c_size_t)
        proc = c.c_void_p(-1)
        if not c.windll.psapi.GetProcessMemoryInfo(proc, c.byref(data), size):
            raise OSError("Cannot verify peak working set")
        peak = data[8 // c.sizeof(c.c_size_t)]
        if not 0 < peak < 700 * 2**20:
            raise MemoryError(peak)
        return peak


HEAD = ((0, 0, (0,)), (1, 1, (0, 1)), (3, 3, (0, 1, 2)), (7, 7, (0, 1, 2, 3)))
STEP = (12, 12, (0, 1, 3, 4))
EXTRA = ((12, 12, (0, 1, 2, 3, 4)), (28, 28, (0, 1, 4, 5)))
CONTACT = HEAD + ((14, 14, (0, 1, 3, 4)),)
END = ((13, 12, (0, 1, 3, 4)), (15, 12, ()))
FOUR = ((13, 12, (0, 1, 2, 3, 4)), (31, 28, ()))
FIVE = ((12, 12, (0, 1, 2, 3, 4)), (29, 28, (0, 1, 4, 5)), (15, 12, ()))


@cache
def graph():
    ss = kernel({ZERO}, HEAD) | kernel({ZERO}, CONTACT)
    for _ in range(30):
        guard()
        more = ss | kernel(ss, (STEP,)) | kernel(ss, EXTRA)
        assert len(more) <= 1889
        if ss == more:
            break
        ss = more
    else:
        raise AssertionError("closure")
    ss = tuple(sorted(ss))
    ix = {s: i for i, s in enumerate(ss)}
    mat = [(i, ix[t], k) for i, s in enumerate(ss) for t, k in edges(s, STEP)]
    gadget = [(i, ix[t], a + b) for i, s in enumerate(ss)
              for u, a in edges(s, EXTRA[0]) for t, b in edges(u, EXTRA[1])]
    assert (len(ss), len(mat)) == (1889, 4959)
    return ss, mat, gadget


def initial(head):
    v = apply({ZERO: 1}, head, Q)
    return [v.get(s, 0) for s in graph()[0]]


def advance(v, which=1, transpose=False):
    out = [0] * len(v)
    for i, j, k in graph()[which]:
        if transpose:
            i, j = j, i
        out[j] += v[i] << (BITS * k)
    return out


def annihilate(head):
    v = initial(head)
    for _ in range(6):
        v = advance(v)
    for deg, root, power in ((1, 1+Q, 3), (1, Q*(1+Q), 3), (1, Q, 2),
                             (1, -Q, 2), (2, Q**3, 2), (2, Q, 2)):
        for _ in range(power):
            z = advance(v)
            if deg == 2:
                z = advance(z)
            v = [b-root*a for a, b in zip(v, z)]
    assert not any(v), "failed polynomial annihilator"


def tail(ops):
    return [sum(terminal(t)*b for t, b in apply({s: 1}, ops, Q).items())
            for s in graph()[0]]


def dot(v, w):
    return sum(x*y for x, y in zip(v, w) if x and y)


def window():
    tails = {4: tail(FOUR), 5: tail(FIVE), 6: tail(END)}
    for j in range(7, 36):
        guard()
        tails[j] = advance(tails[j-1], transpose=True)
    contact = initial(CONTACT)
    table = {(1, r): dot(contact, tails[r]) for r in range(7, 36)}
    v = advance(initial(HEAD))
    for i in range(4, 36):
        guard()
        v = advance(v)
        w = advance(v, 2)
        for j in range(4, i+1):
            if i > 31 and j >= 14:
                continue
            table[i, j] = table[j, i] = dot(v if j < 6 else w, tails[j])
    return table


def filter_axes(t):
    for a in (1, 2, 3):
        for p, r in ((2, 0), (0, 2)):
            t = {(i, j): x - (t.get((i-p, j-r), 0) << (BITS*a))
                 for (i, j), x in t.items()}
    return t


def strip(u, d):
    # Apply D a second time along r only; split the sequence before r=12.
    w = [u.get((d, r), 0) if r >= 12 else 0 for r in range(36)]
    for a in (1, 2, 3):
        w = [x - (w[j-2] << (BITS*a) if j >= 2 else 0) for j, x in enumerate(w)]
    return [u.get((d, r), 0) if r < 12 else x for r, x in enumerate(w)]


def digits(v):
    p = []
    while v:
        r = v % Q
        if 2*r >= Q:
            r -= Q
        p.append(r)
        v = (v-r)//Q
    return p


def propose(h, n):
    # Candidate only. The identities below are verified without assuming
    # that interpolation, division, or decoding here is exact in Z[q].
    h = [(1+Q)**(2*(5-j))*x for j, x in enumerate(h)]
    z = Q**2
    g = 1-z
    v = [sum(comb(3, k)*(-z)**(3-k)*h[i+k] for k in range(4))*z**2
         for i in range(3)]
    delta = [v[0], v[1]-v[0], v[2]-2*v[1]+v[0], 0, 0]
    lo = [(g*g*delta[i]-3*g*delta[i+1]+6*delta[i+2]) // (g**4 * Q**10)
          for i in range(3)]
    assert any(lo)
    e = 0
    while all(x % (1+Q) == 0 for x in lo):
        lo = [x//(1+Q) for x in lo]
        e += 1
    off = e-11
    return off, 2*n+3-12-off, [digits(v) for v in lo]


def formula(params, s):
    off, t, ps = params
    crest = t+2*s
    p = [0]*(crest+1)
    for i, low in enumerate(ps):
        for k, c in enumerate(low):
            p[k] += comb(s, i)*c
            p[crest-k] -= comb(s, i)*c
    p = list(accumulate(p))
    assert p.pop() == 0
    for _ in range(2*s+off):
        p = [x+y for x, y in zip([0]+p, p+[0])]
    return [0]*6+p


def positive(params):
    off, t, ps = params
    deg = max(map(len, ps))-1
    assert off >= 0 and t >= deg and len(ps) == 3
    assert all(min(accumulate(p), default=0) >= 0 for p in ps)
    for s in range(max(0, (2*deg-t)//2+1)):
        assert min(formula(params, s)) >= 0


def check(x, p):
    assert min(p, default=0) >= 0 and sum(map(abs, p)) < Q//2
    assert sum(v << (BITS*i) for i, v in enumerate(p)) == x, "identity"


def direct(d):
    # Independent oracle at order eight: distinct topological orientations.
    es = [(u, (u+j)%8) for u in range(8) for j in (1, 2)] + [(0, 3), (d, d+3)]
    seen = set()
    p = [0]*19
    for order in permutations(range(8)):
        pos = dict(zip(order, range(8)))
        code = sum((pos[u] < pos[v]) << j for j, (u, v) in enumerate(es))
        if code in seen:
            continue
        seen.add(code)
        before = [[] for _ in range(8)]
        non_sinks = set()
        for u, v in es:
            if pos[u] > pos[v]:
                u, v = v, u
            before[v].append(u)
            non_sinks.add(u)
        if len(non_sinks) == 7:
            down = [{i} for i in range(8)]
            for v in order:
                for u in before[v]:
                    down[v].update(down[u])
            p[code.bit_count()] += sum(len(a) == 3 for a in down)-1
    return p


def main():
    guard()
    assert (1 << (3*70+2+9)) < Q//2
    assert (1 << (3*29+2))*3**14 < Q//2
    annihilate(HEAD)
    annihilate(CONTACT)
    print("both head identities PASS; states 1889; STEP 4959")
    t = window()
    for d in (1, 4):
        p = direct(d)
        check(t[d, 8-d], p)
        print("order 8", d, p)
    u = filter_axes(t)
    bands = corners = box = 0
    for d in (1, *range(4, 14)):
        w = strip(u, d)
        for r in range(7 if d == 1 else 4, 24):
            check(w[r], digits(w[r]))
            corners += 1
        for b in (24, 25):
            params = propose(w[b::2], d+b)
            positive(params)
            for s in range(6):
                check(w[b+2*s], formula(params, s))
            bands += 1
    for a in (14, 15):
        for b in (14, 15):
            params = propose([u[a, b+2*i] for i in range(6)], a+b)
            positive(params)
            for i in range(9):
                for j in range(9):
                    check(u[a+2*i, b+2*j], formula(params, i+j))
                    box += 1
    print("corners", corners, "strips", bands, "interior identities", box)
    params[2][0][0] += 1
    try:
        check(u[15, 15], formula(params, 0))
    except AssertionError as exc:
        assert str(exc) == "identity"
    else:
        raise AssertionError("mutation survived")
    print("mutated K0 rejected; PASS; peak working set bytes", guard())


if __name__ == "__main__":
    main()
