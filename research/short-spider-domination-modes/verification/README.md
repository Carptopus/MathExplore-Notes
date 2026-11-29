# Computational supplement: leaf deletion in short spiders

The reference table in the archive contains 2,169 certified endpoint intervals. Each interval holds for every integer on a specified infinite tail, not just for a sampled spider. The table does **not** store every intermediate Newton coefficient.

**Inspect the reference result (any platform, Python standard library).** Extract the archive to a fresh directory. At its root:

```text
python -B check_table.py reference/residual-batch-v1.json
```

This independently reconstructs the residual cases by integer cross-multiplication and checks all 5,877 comparisons, including the 1,306 with a change of residue block. It checks the *consequences* of the certified intervals, not their individual signs.

**Regenerate the signs (Windows x64, tested with CPython 3.13.11, no additional packages).** Start in a fresh extracted copy; the reference data are intentionally *outside* the verifier's output directory. In PowerShell:

```powershell
py -3.13 -m venv --without-pip .venv
.\.venv\Scripts\python.exe -B -u -X utf8 loops/SPIDER-DOMINATION-MODES-0001/verify_residual_batch.py
.\.venv\Scripts\python.exe -B check_table.py loops/SPIDER-DOMINATION-MODES-0001/verification/results/residual-batch-v1.json
```

Do not enable Python optimization (`-O`). The frozen verifier evaluates the numerator at enough integers to determine its Newton coefficients exactly, then certifies the signs for the entire integer tail. It refuses to overwrite an existing result. The historical directory names inside the archive preserve the exact imports and input hashes of the verified run. The auxiliary file under `LOGBM3-RECOVERY-GATE-0002` supplies the Windows resource-limit structure, not a mathematical result. The full run is single-process, with a 256 MiB memory limit and 600 s wall limit. The reference run took about 28 s.

To compare a regenerated result with the reference, check `source_sha256`, `endpoint_rows`, `old_profiles`, `edge_types`, `comparisons` and `unresolved` for exact equality. Elapsed time and peak memory are machine-dependent; the hash of the full regenerated JSON need not match. The reference JSON has SHA-256 `58F295D7980797BA64B3F3DE9B1AE2F5D82D170306E3B56BB24A19F6BF744D69`. The bundle does not rerun the published small-order computations of Burcroff and O'Brien or verify Wang's single-spider theorem. Code: MIT; documentation and reference data: CC BY 4.0 (see the enclosed license files).
