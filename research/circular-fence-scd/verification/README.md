# Bounded independent verification

`check_split.py` checks the two-block partition that the manuscript uses to
build symmetric chain decompositions. It enumerates the labelled ideals of
small circular fences directly from the oriented ring and compares them with
the two blocks of the decomposition: the ideals of the straightened fence,
and the product of a chain with the ideals of the shorter fence.

Requirements: Python 3 only. The program uses the standard library
exclusively (`itertools`, `time`); no third-party package and no network
access is needed.

Run from this entry directory:

```powershell
python -X utf8 .\verification\check_split.py
```

Expected output:

```
PASS: 70 shapes, 4784 labelled ideals, two destructive controls per shape
```

## Scope and boundary

The program cuts the ring at its first three runs, so it exercises the block
decomposition and not the choice of the cut. It is limited to fences with at
most 13 vertices and asserts that bound; the checked shapes have at most 12
vertices and at least 6 segments. The ideals of a shape are obtained by
filtering all $2^n$ labelings of its vertices against the oriented ring
edges, so the enumeration is exhaustive at these sizes. Each shape is also
given a runtime budget.

The checked shapes are all 64 six-segment run lists with entries in
$\{1,2\}$, together with $(1,3,2,2,1,1)$, the eight-segment lists
$(1,\dots,1)$, $(2,1,\dots,1)$ and $(2,1,2,1,2,1,2,1)$, the ten-segment list
$(1,\dots,1)$, and the ten-segment list $(1,2,1,\dots,1)$.

For every shape the program verifies that the two blocks are disjoint and
that together they contain exactly the labelled ideals of the original
fence, so the straightened-fence ideals and the product block are ideals of
the original lattice. Two destructive controls per shape check that the
partition is exact: replacing the added edge of the shorter fence by its
opposite, and dropping it, must break the partition.

This is finite verification of the block decomposition on those shapes. It is
not a proof of the decomposition in general, it does not check the choice of
the cut, and it does not build the symmetric chains themselves; the general
argument, including the four-segment case, is in the manuscript.
