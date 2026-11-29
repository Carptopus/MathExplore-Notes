# Exact verification of the notched-radius counterexample

`verify_geometric_flip.py` uses exact polynomial arithmetic to apply the
tagged-arc mutation sequence in both D6 orientations. It checks that the
mutation sequence restores the star, obtains
\((1,2,3,2,2,1,1)\) and its reverse, and verifies that both fail the
almost-interlacing inequalities. It then matches every monomial in the
principal-coefficient polynomial to a labelled ideal of the stated six-vertex
fence.

Requirements: Python 3 and the pinned SymPy release in `requirements.txt`.
The program makes no network request.

From this entry directory:

```powershell
python -m pip install -r .\verification\requirements.txt
python -X utf8 .\verification\verify_geometric_flip.py
```

The program exits with status 0 and ends with the coefficient-label map and
monomial support:

```text
v1,...,v6 -> coefficient labels: [(1, 2, 3, 0, 5, 4)]
support: [0, 2, 6, 16, 18, 22, 30, 48, 50, 54, 62, 63]
```

## Scope and boundary

This is a bounded exact check of the counterexample, the dual polynomial, the
intermediate star restoration, and the monomial-to-ideal match. The asserted
failure of the inequalities is a required check, not a destructive-control
experiment. The script does not establish the general no-change or one-change
theorems, prove novelty, or replace the manuscript proof.
