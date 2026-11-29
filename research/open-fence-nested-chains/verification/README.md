# Bounded independent verification

`check_certificate.py` checks the 19-chain certificate in
`lex-obstruction-scd.txt` for the ten-point fence
$(2,1,1,1,1,1,2)$. It reconstructs all 105 labelled ideals from the 1024
vertex masks, verifies complete coverage without repetition, checks that every
step adds exactly one vertex, and confirms that every chain has endpoint-rank
sum 10. Two destructive controls reject dropping the final chain and reversing
the longest chain.

Requirements: Python 3 only. The program uses the standard library exclusively
and makes no network request.

Run from this entry directory:

```powershell
python -X utf8 .\verification\check_certificate.py
```

Expected output:

```
PASS: 105 ideals, 19 symmetric saturated chains, two destructive controls
```

## Scope and boundary

This is a finite calibration on an example already present in the preceding
literature. It is not a proof of the general theorem, does not establish
novelty, and is not used as a premise by the manuscript. The general argument
is in `main.tex`.
