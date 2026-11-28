"""Bounded regression for S1: actual labelled ideals, not just the rank polynomial."""
from itertools import product
from time import monotonic


def ring(a):
    n, j, edges = sum(a), 0, []
    for k, length in enumerate(a):
        for _ in range(length):
            v = (j + 1) % n
            edges.append((j, v) if k % 2 == 0 else (v, j))
            j = v
    return edges


def ideals(vertices, edges):
    bits = [1 << v for v in vertices]
    tests = [(1 << x, 1 << y) for x, y in edges]
    for i in range(1 << len(bits)):
        mask = sum(b for j, b in enumerate(bits) if (i >> j) & 1)
        if all(not mask & hi or mask & lo for lo, hi in tests):
            yield mask


def split(a):
    n = sum(a)
    assert n <= 13
    vs = list(range(n))
    edges = ring(a)
    l, m, _ = a[:3]
    peak, valley = l, l + m
    B, D = l - 1, l + m + 1
    ychain = list(range(valley, peak - 1, -1))
    ys = set(ychain)
    outer = [e for e in edges if not ys.intersection(e)]
    internal = [e for e in edges if set(e) <= ys]
    flat = set(ideals(vs, outer + internal + [(B, valley), (peak, D)]))
    short_vertices = [v for v in vs if v not in ys]
    prefixes = [sum(1 << v for v in ychain[:j]) for j in range(1, m + 1)]

    def inflate(extra):
        return {z | s for z in ideals(short_vertices, outer + extra) for s in prefixes}

    rest = inflate([(D, B)])
    old = set(ideals(vs, edges))
    assert flat.isdisjoint(rest) and old == flat | rest
    # Reversing or dropping the short edge must break the exact partition.
    for broken in ([(B, D)], []):
        wrong = inflate(broken)
        assert flat & wrong or flat | wrong != old
    return len(old)


if __name__ == "__main__":
    start = monotonic()
    shapes = list(product((1, 2), repeat=6))
    shapes += [(1, 3, 2, 2, 1, 1), (1,) * 8, (2,) + (1,) * 7,
               (2, 1, 2, 1, 2, 1, 2, 1), (1,) * 10, (1, 2) + (1,) * 8]
    total = 0
    for shape in shapes:
        assert monotonic() - start < 18
        total += split(shape)
    print(f"PASS: {len(shapes)} shapes, {total} labelled ideals, two destructive controls per shape")
