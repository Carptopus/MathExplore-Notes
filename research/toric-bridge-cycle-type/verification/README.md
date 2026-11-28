# Bounded independent verification

`check_bridge_spectrum.py` recomputes the bridge-sum orbit spectrum by brute
force and compares it with the bridge formula of the manuscript. The
enumeration uses the literal label toggles of the action, independently of the
cycle-band representation used in the proof.

Requirements: Python 3 only. The program uses the standard library
exclusively (`collections`, `itertools`, `math`); no third-party package and
no network access is needed.

Run from this entry directory:

```powershell
python -X utf8 .\verification\check_bridge_spectrum.py
```

## Scope and boundary

The program enumerates all absolute states of the bridge sum, that is all
labelings together with the pointer, for graphs with at most n = 8 vertices in
total; the program asserts `2 <= n <= 8`. The state space has n·n! elements,
so the enumeration is exhaustive inside that bound and is not attempted for
larger graphs.

For every checked case the program verifies that the orbit histogram obtained
from literal label toggles equals the histogram predicted by the bridge
formula, including its gcd(r, t) factor; that the whole state space of n·n!
states is accounted for; and that the control histogram obtained by omitting
the gcd(r, t) factor is detected as different whenever that factor
contributes (`omit_gcd_detected`).

The checked cases are the bridge sum of two single vertices, a diamond with a
pendant vertex, a square with a pendant edge, and the bridge sum of two
diamonds joined at either endpoint.

This is finite verification at n <= 8 of the computational content of the
formula. It is not a proof of the formula for arbitrary graph size; the
general argument is in the manuscript.
