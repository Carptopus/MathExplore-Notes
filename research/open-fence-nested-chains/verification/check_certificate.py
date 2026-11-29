"""Exact 10-vertex certificate, bit i = ith vertex of the path, starting at 0."""
from itertools import pairwise
from pathlib import Path


def valid(chains):
    word = "++-+-+-++"
    n = len(word) + 1
    edges = [(i, i+1) if ch == "+" else (i+1, i) for i, ch in enumerate(word)]
    ideals = {x for x in range(1 << n) if all(
        not (x >> b) & 1 or (x >> a) & 1 for a, b in edges)}
    seen = [x for chain in chains for x in chain]
    return (len(ideals) == 105 and set(seen) == ideals and len(seen) == len(ideals)
            and all(c and c[0].bit_count() + c[-1].bit_count() == n for c in chains)
            and all(x & y == x and (x ^ y).bit_count() == 1
                    for c in chains for x, y in pairwise(c)))


if __name__ == "__main__":
    data = Path(__file__).with_name("lex-obstruction-scd.txt")
    chains = [list(map(int, line.split())) for line in data.read_text().splitlines()]
    assert valid(chains)
    assert not valid(chains[:-1])
    assert not valid([list(reversed(chains[0])), *chains[1:]])
    print(f"PASS: 105 ideals, {len(chains)} symmetric saturated chains, two destructive controls")
