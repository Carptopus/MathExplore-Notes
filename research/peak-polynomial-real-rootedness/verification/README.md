# Exact circle certificate

`circle_guard.py` checks the finite inequality certificate used in the proof
of the uniform disk proposition. It uses exact rational and Gaussian-rational
arithmetic through SymPy. It does not sample roots or use floating-point
substitution.

Requirements: Python 3 and the pinned SymPy release in `requirements.txt`.
The program makes no network request.

From this entry directory, run with optimization disabled:

```powershell
python -m pip install -r .\verification\requirements.txt
python -B -c "import sys, runpy; sys.flags.optimize == 0 or sys.exit('Disable Python optimization'); runpy.run_path('verification/circle_guard.py', run_name='__main__')"
```

The expected final line is:

```text
PASS: comparison has one zero; 52 strict rational arc inequalities; max depth 0
```

## Scope and boundary

The certificate proves linear-term dominance for the comparison polynomial
and 13 strict Bernstein control-point inequalities over each of four rational
arcs. It verifies the finite portion of the long-tail disk lemma. It does not
prove the analytic estimates or the classification theorem, and it is not a
replacement for reading the manuscript proof.
