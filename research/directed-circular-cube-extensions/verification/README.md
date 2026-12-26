# Exact checks for the two-part theorem

Let $N=d+r\ge 8$. Start with the directed square on $N$ vertices and add
the arcs $0\to3$ and $d\to d+3$ (indices modulo $N$). Here $b$ denotes
the smaller of the **two parts on this graph**, not the smaller part before
deleting a color from the directed cube.

## Running the checks

Use ordinary CPython with its standard library (tested with 64-bit CPython
3.13.11 on Windows). No package installation, network, data files, random
seeds or machine-specific paths are needed. Keep the three directories
together: some scripts import their siblings by paths relative to the file.
Start in the paper directory, one level above this README's directory.
Run each line in a fresh process, in order. Replace `python` with your
interpreter path if necessary. Assertions must be enabled (no `-O`, `-OO`
or `PYTHONOPTIMIZE`).

```text
python -B -X utf8 verification/CIRCULAR-CUBE-REVERSE-0001/reverse_certificate.py
python -B -X utf8 verification/CIRCULAR-CUBE-REVERSE-0001/wrap_edges.py
python -B -X utf8 verification/CIRCULAR-CUBE-ALL-PAIRS-0001/small_side.py 2
python -B -X utf8 verification/CIRCULAR-CUBE-ALL-PAIRS-0001/small_side.py 4
python -B -X utf8 verification/CIRCULAR-CUBE-ALL-PAIRS-0001/opening.py tail
python -B -X utf8 verification/CIRCULAR-CUBE-ALL-PAIRS-0001/opening.py corner
```

The shared module `CIRCULAR-CUBE-TWO-CHORD/mixed_projected_transfer.py`
supplies transition functions; it is **not** a seventh test. The files
compute the checks from scratch. Verify that all six commands exit with
status zero. The programs sample elapsed time (90 s per process) and, on
Windows, peak working set (700 MiB) at checkpoints. These checks are not
continuous resource limits. A timeout or other exception is not a result
about the theorem.

## What to expect

| Run | Finite computation | Output landmarks |
|---|---|---|
| 1 | $b=3$, the two initial rows and the main range of gaps | 1,889 states, 4,959 ordinary transitions; direct order-eight comparisons at gaps 1 and 4; 217 corner terms, 22 strips, 324 interior identities |
| 2 | $b=3$, the two remaining wrap-around gaps | Gaps 2 and 3: 18 and 19 corner terms respectively, each with two six-term strips |
| 3 | $b=2$ | 1,040 states, 2,873 transitions; four order-eight controls; 324 corner terms, 30 strips, 324 interior identities |
| 4 | $b=4$ | 3,051 states, 8,057 transitions; the same check counts as in run 3 |
| 5 | Large-side comparison, $b\ge5$ | 400 majorant identities and 6 strips; 67, 118, 130, 130 representative words; 32 lower bounds and 64 comparison strips |
| 6 | Small orders in the large-side case | All gaps up to exchange for orders 10 through 15, plus the control at order 16 and gap 8 |

The first five runs also check that a deliberately altered value is
rejected. The peak-memory numbers printed at the end are platform-dependent.
The sixth run uses finite inclusion-exclusion instead of the large-order
comparison.

Runs 1, 2, 4, 5 and 6 supply the computer-assisted steps of the proof.
Run 3 is a cross-check: for $b=1,2$ the one-large-part orientation
formula already proves the required sign, without a transfer.

The manuscript proves why the transfer counts the desired signed
coefficient, why the finite identities extend to arbitrary gaps, and why
representative words suffice. The one-large-part theorem is independent
of these finite checks.
The code does not test a general unimodality assertion for two parts.

File digests are in [SHA256SUMS](../SHA256SUMS). The scripts are distributed
under the [MIT license](LICENSE-CODE-MIT.txt).
