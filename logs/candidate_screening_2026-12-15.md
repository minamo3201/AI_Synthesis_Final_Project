# Candidate screen execution log

Date: 2026-12-15 (Asia/Seoul)

## Input provenance and validation

PubChem records were used for neutral parent structures: propranolol CID 4946, lidocaine CID 3676, and metoprolol CID 4171. PubChem connectivity SMILES preserve unspecified stereochemistry where appropriate. RDKit in `.venv/aizynthfinder` parsed all three. Canonical SMILES/formulas:

- Propranolol: `CC(C)NCC(O)COc1cccc2ccccc12`, `C16H21NO2`.
- Lidocaine: `CCN(CC)CC(=O)Nc1c(C)cccc1C`, `C14H22N2O`.
- Metoprolol: `COCCc1ccc(OCC(O)CNC(C)C)cc1`, `C15H25NO3`.

Input source links and exact PubChem CID SMILES are in `results/candidate_screening/input.json`.

## Environment and command

- AiZynthFinder 4.4.1, repository `https://github.com/MolecularAI/aizynthfinder`, `master`, commit `21ff546d5f22331b078390a2f12dc04defc3f39c`.
- CPython 3.12.10, isolated `.venv/aizynthfinder`, ONNX Runtime CPU. Existing six verified policy/template/stock files reused; no downloads.
- Runs were sequential; each used `--iteration-limit 40 --time-limit 60 --timeout-grace 30 --max-transforms 6 --return-first`. The wrapper's new process timeout is model limit + 30 seconds, writes explicit `*_status.json` success/failure/timeout state, and captures stdout/stderr to `.log`. No test run exceeded the timeout.

Commands executed:

```powershell
.\.venv\aizynthfinder\Scripts\python.exe skill\synthesis-report\scripts\run_aizynthfinder.py --smiles 'CC(C)NCC(COC1=CC=CC2=CC=CC=C21)O' --output results\candidate_screening\propranolol\aizynthfinder.json --iteration-limit 40 --time-limit 60 --timeout-grace 30 --max-transforms 6 --return-first
.\.venv\aizynthfinder\Scripts\python.exe skill\synthesis-report\scripts\run_aizynthfinder.py --smiles 'CCN(CC)CC(=O)NC1=C(C=CC=C1C)C' --output results\candidate_screening\lidocaine\aizynthfinder.json --iteration-limit 40 --time-limit 60 --timeout-grace 30 --max-transforms 6 --return-first
.\.venv\aizynthfinder\Scripts\python.exe skill\synthesis-report\scripts\run_aizynthfinder.py --smiles 'CC(C)NCC(COC1=CC=C(C=C1)CCOC)O' --output results\candidate_screening\metoprolol\aizynthfinder.json --iteration-limit 40 --time-limit 60 --timeout-grace 30 --max-transforms 6 --return-first
.\.venv\aizynthfinder\Scripts\python.exe skill\synthesis-report\scripts\summarize_candidate_screen.py
.\.venv\aizynthfinder\Scripts\python.exe skill\synthesis-report\scripts\plot_candidate_structures.py
```

## Results and limitations

| Candidate | Exit/status | Top route | Leaves in ZINC snapshot | Top template class | Search score |
|---|---|---|---:|---|---:|
| Propranolol | success | solved, one reaction, two terminal precursors | 2/2 | `0.0 Unrecognized` | 0.9976287063 |
| Lidocaine | success | solved, one reaction, two terminal precursors | 2/2 | `0.0 Unrecognized` | 0.9976287063 |
| Metoprolol | success | solved, three reactions, four terminal precursors | 4/4 | `0.0 Unrecognized` for returned steps | 0.9865529289 |

For metoprolol, an intermediate epoxide is not in the stock; the returned route decomposes it further, and the four terminal nodes are stock-marked. ZINC presence does not prove current commercial availability. The top model route and first returned reaction suggested by AiZynthFinder are not validated synthesis procedures. The report therefore does not rank route score as evidence of real feasibility. No conditions, temperatures, experimental yields, procurement check, or target confirmation was produced.

The summary generator compared the canonical target to the raw model result target and checked every top-route terminal leaf's stock flag. The final result and candidate structure graphic are under `results/candidate_screening/`.

## Failures and resource observations

- The three model processes completed successfully; no timeout or OOM occurred.
- Host free RAM observed after the first and second run: approximately 7.86 GiB of 15.69 GiB. C: free space: approximately 103.3 GiB. Searches were separated and sequential.
- The wrapper timeout implementation was exercised on successful invocations, but its timeout branch was not artificially forced. No output is labeled as a timeout.
- No candidate was selected as the final project target. Selection remains gated pending conditions, route chemistry review, additional model evidence and user confirmation.
