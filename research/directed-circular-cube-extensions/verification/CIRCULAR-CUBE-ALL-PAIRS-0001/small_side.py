"""Exact signed two-domain scan for the small-side exceptions."""
import sys
from functools import lru_cache, cache
from pathlib import Path
from math import comb
from itertools import accumulate, permutations
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CIRCULAR-CUBE-REVERSE-0001"))
from reverse_certificate import (Q, BITS, ZERO, guard, HEAD, CONTACT, STEP,
                                 EXTRA, END, FOUR, FIVE, digits, positive,
                                 propose, check, formula)
from wrap_edges import TWO, THREE
if not __debug__:
    raise RuntimeError("Assertions required.")
# Specialization of mixed_projected_transfer.edges to a general ceiling b.
@lru_cache(49000)
def edges(s,op):
    rows,colour,out,m,k0,k1=s
    nb,fw,keep=op
    n=len(rows);bit=1<<n;full=2*bit-1
    kept=sum(1<<i for i in keep);gone=full^kept
    def pack(x):return sum((x>>j&1)<<i for i,j in enumerate(keep))
    ret=[]
    for flag in (0,1):
        if m+flag>LIMIT:continue
        cr=colour+bit*flag;other=nb&(colour if flag==0 else ~colour)
        # Every cross edge is directed marked -> unmarked, and is not
        # an internal out-edge when certifying the two induced single sinks.
        forced_pred=other if not flag else 0
        same=nb^other
        pred=same
        while True:
            succ=same^pred;after=succ
            for i,r in enumerate(rows):
                if succ>>i&1:after|=r
            if not after&pred:
                rr=tuple(r|after|bit if (r|1<<i)&pred else r for i,r in enumerate(rows))+(after,)
                oo=out|pred|(bit if succ else 0)
                sinks=gone&~oo
                z=k0+(sinks&~cr).bit_count();o=k1+(sinks&cr).bit_count()
                if z<=1 and o<=1:
                    # Once all marks disappear from the frontier no future
                    # marked vertex can connect to them.
                    if not (0<m+flag<LIMIT and not cr&kept):
                        nk=(tuple(pack(rr[i]) for i in keep),pack(cr),pack(oo),m+flag,z,o)
                        inc=forced_pred|pred
                        w=(inc&fw).bit_count()+((nb^inc)&~fw).bit_count()
                        ret.append((nk,w))
            if pred==0:break
            pred=(pred-1)&same
    return tuple(ret)

def kernel(states,ops):
    for op in ops:
        states={t for s in states for t,w in edges(s,op)}
    return states

def apply(tab,ops,q):
    for op in ops:
        new={}
        for s,v in tab.items():
            for t,w in edges(s,op):new[t]=new.get(t,0)+v*q**w
        tab=new
    return tab

def terminal(s):
    _,_,_,m,k0,k1=s
    if (k0,k1,m)==(1,1,LIMIT):return 1
    if (k0,k1,m)==(1,0,0):return -1
    return 0



@cache
def graph():
    ss = kernel({ZERO}, HEAD) | kernel({ZERO}, CONTACT)
    for _ in range(30):
        guard()
        more = ss | kernel(ss, (STEP,)) | kernel(ss, EXTRA)
        assert len(more) <= 7500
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
    print("states, steps", len(ss), len(mat), flush=True)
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
    for _ in range(8):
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
    for j in range(7, 38):
        guard()
        tails[j] = advance(tails[j-1], transpose=True)
    contact = initial(CONTACT)
    table = {(1, r): dot(contact, tails[r]) for r in range(7, 38)}
    v = initial(HEAD)
    wrap = {2: tail(TWO), 3: tail(THREE)}
    for i in range(4, 38):
        for j in (2, 3):
            if i+j >= 8:
                table[j, i] = dot(v, wrap[j])
        v = advance(v)
    v = advance(initial(HEAD))
    for i in range(4, 38):
        guard()
        v = advance(v)
        w = advance(v, 2)
        for j in range(4, i+1):
            if i > 33 and j >= 16:
                continue
            table[i, j] = table[j, i] = dot(v if j < 6 else w, tails[j])
    return table

def filt(t):
    for a in (1, 2, 3):
        for p, r in ((2, 0), (0, 2)):
            t = {(i, j): x - (t.get((i-p, j-r), 0) << (BITS*a)
                              if (not p or i >= 6) else 0)
                 for (i, j), x in t.items()}
    return t

def strip(u, d):
    w = [u.get((d, r), 0) for r in range(38)]
    for a in (1, 2, 3):
        w = [x - (w[j-2] << (BITS*a) if j >= 16 else 0) for j, x in enumerate(w)]
    return w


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
            p[code.bit_count()] += sum(len(a) == LIMIT for a in down)-1
    return p



def run():
    guard()
    assert 2**(3*66+2+9) < Q//2
    assert 2**(3*31+2)*3**14 < Q//2
    annihilate(HEAD)
    annihilate(CONTACT)
    t = window()
    for d in (1, 2, 3, 4):
        check(t[d, 8-d], direct(d))
    u = filt(t)
    corner = 0
    for d in range(1, 16):
        w = strip(u, d)
        for r in range(max(4, 8-d), 26):
            check(w[r], digits(w[r]))
            corner += 1
        for r in (26, 27):
            params = propose(w[r::2], d+r)
            positive(params)
            for j in range(6):
                check(w[r+2*j], formula(params, j))
    for a in (16, 17):
        for b in (16, 17):
            params = propose([u[a, b+2*j] for j in range(6)], a+b)
            positive(params)
            for i in range(9):
                for j in range(9):
                    check(u[a+2*i, b+2*j], formula(params, i+j))
    params[2][0][0] += 1
    try:
        check(u[17, 17], formula(params, 0))
    except AssertionError as exc:
        assert str(exc) == "identity"
    else:
        raise AssertionError("mutation survived")
    print("b", LIMIT, "two rows annihilated; n=8 controls 4; corners", corner,
          "strips 30, box 324, mutation rejected; PASS; peak", guard())


if __name__ == "__main__":
    LIMIT = int(sys.argv[1])
    assert LIMIT in (2, 4)
    run()
