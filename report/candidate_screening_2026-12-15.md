# Preliminary drug-candidate screen

Date: 2026-12-15 (Asia/Seoul)

This is a screening record, not a final target selection. The molecules and structures were taken from PubChem records; no professor-example route or prediction was copied. Each input was parsed with RDKit and matched against the returned AiZynthFinder target.

## Candidates and actual CPU search outputs

| Candidate | PubChem structure | AiZynthFinder top route | Terminal stock | Interpretation |
|---|---|---:|---:|---|
| Propranolol, stereochemistry unspecified | CID 4946; C16H21NO2 | 1 step; solved; 2 routes returned | 2/2 | Candidate route is a one-step suggestion from an N-isopropyl azetidinol and naphthol. The model reaction class is `0.0 Unrecognized`; ring-opening chemistry requires independent review. |
| Lidocaine | CID 3676; C14H22N2O | 1 step; solved; 2 routes returned | 2/2 | The suggestion disconnects toward diethylamine and an aryl chloroacetamide. The model class is `0.0 Unrecognized`; condition and practical feasibility are unverified. |
| Metoprolol, stereochemistry unspecified | CID 4171; C15H25NO3 | 3 steps; solved; 4 routes returned | 4/4 | The suggested tree includes an aryl glycidyl ether/epoxide branch and amine coupling. Every terminal node is listed in the configured ZINC stock; this does not establish supplier availability. The model classes are `0.0 Unrecognized`; each step needs chemistry review. |

The score values and all raw trees are in `results/candidate_screening/`. Propranolol and lidocaine both received 0.9976; metoprolol received 0.9866. These are AiZynthFinder route-search scores, **not yield predictions, probabilities, or experimental success estimates**. The candidate figure is `results/candidate_screening/candidate_structures.png`.

## Independent route-chemistry cross-check

Patent examples provide a useful plausibility check, but do not validate the model reaction or replace a literature review:

- **Lidocaine:** the model's proposed final coupling of diethylamine with 2-chloro-N-(2,6-dimethylphenyl)acetamide is consistent with a documented lidocaine process. That process first prepares the chloroacetamide from 2,6-dimethylaniline and chloroacetyl chloride, then substitutes diethylamine. Thus the model's one-step route starts from a known advanced intermediate; it does not represent the full synthesis from simple raw materials. [CN110938012A](https://patents.google.com/patent/CN110938012A/en)
- **Propranolol:** AiZynthFinder instead proposes naphthol plus N-isopropyl azetidinol in one reaction, classified by the model as unrecognized. Patent routes document naphthol etherification with epichlorohydrin to a glycidyl/epoxide intermediate, followed by isopropylamine ring opening. The model's stock-marked precursor route therefore differs from the documented route and needs stronger scrutiny. [GB2238786A](https://patents.google.com/patent/GB2238786A/en), [CN113511979A](https://patents.google.com/patent/CN113511979A/en)
- **Metoprolol:** the route tree contains the common sequence from 4-(2-methoxyethyl)phenol through a glycidyl ether/epoxide to isopropylamine opening. A U.S. patent documents this phenol–epichlorohydrin step followed by isopropylamine. AiZynthFinder additionally proposes making epichlorohydrin from allyl chloride and m-chloroperoxybenzoic acid; this upstream model suggestion remains unverified and is not needed when epichlorohydrin is treated as a purchased reagent. [US20090247642A1](https://patents.google.com/patent/US20090247642A1/en), [US6252113B1](https://patents.google.com/patent/US6252113B1/en)

At the time of this initial screen, lidocaine was a **provisional route-review lead** because its final disconnection matches a documented final-stage operation. After Parrot inference and broader route comparison, the updated provisional ranking is in `report/candidate_selection_proposal_2026-12-15.md`, which places metoprolol first for the documented two-step subroute. Neither document finalizes the drug; user confirmation is still required.

## Execution record

- Source: AiZynthFinder 4.4.1, official `master` commit `21ff546d5f22331b078390a2f12dc04defc3f39c`; existing verified CPU ONNX/template/ZINC assets were reused.
- Environment: `.venv/aizynthfinder`, CPython 3.12.10, ONNX Runtime CPU provider.
- Candidates ran sequentially with iteration limit 40, model search limit 60 seconds, wrapper process timeout 90 seconds, maximum 6 transforms and return-first enabled. All three completed before timeout. RAM after each run remained about 7.86 GiB free; C: had about 103.3 GiB free.
- Raw per-candidate JSON, captured stdout/stderr, summary and status files are preserved beside each result. A project summarizer checked raw result targets match the requested structures and verified the top-route terminal nodes are all marked in stock.
- Commands can be replayed from the project root (each call has the same common limits):

```powershell
.\.venv\aizynthfinder\Scripts\python.exe skill\synthesis-report\scripts\run_aizynthfinder.py --smiles 'CC(C)NCC(COC1=CC=CC2=CC=CC=C21)O' --output results\candidate_screening\propranolol\aizynthfinder.json --iteration-limit 40 --time-limit 60 --timeout-grace 30 --max-transforms 6 --return-first
.\.venv\aizynthfinder\Scripts\python.exe skill\synthesis-report\scripts\run_aizynthfinder.py --smiles 'CCN(CC)CC(=O)NC1=C(C=CC=C1C)C' --output results\candidate_screening\lidocaine\aizynthfinder.json --iteration-limit 40 --time-limit 60 --timeout-grace 30 --max-transforms 6 --return-first
.\.venv\aizynthfinder\Scripts\python.exe skill\synthesis-report\scripts\run_aizynthfinder.py --smiles 'CC(C)NCC(COC1=CC=C(C=C1)CCOC)O' --output results\candidate_screening\metoprolol\aizynthfinder.json --iteration-limit 40 --time-limit 60 --timeout-grace 30 --max-transforms 6 --return-first
.\.venv\aizynthfinder\Scripts\python.exe skill\synthesis-report\scripts\summarize_candidate_screen.py
.\.venv\aizynthfinder\Scripts\python.exe skill\synthesis-report\scripts\plot_candidate_structures.py
```

## Cross-model fit and remaining checks

- Candidate route searches produced no reagent/solvent/temperature predictions. ASKCOS and Parrot have not yet run because WSL is not installed. No SynthEx strategy result exists; its Windows offline demo failed at source checkpoint digest verification and must be retried unchanged in Linux/WSL. Do not infer any condition result from the route planner.
- Five precursor-to-target reaction SMILES were mechanically prepared from the saved route trees for later review at `results/candidate_screening/condition_inputs_review_only.csv`. RDKit parsing passed; all five are flagged review-only because the reaction template classes are unrecognized. They have not been submitted to a condition model.
- Yield-BERT's verified evaluation is on a Buchwald–Hartwig HTE set. These planner outputs are labeled `Unrecognized`, not validated as Buchwald–Hartwig transformations. Therefore no candidate-specific Yield-BERT output is currently applicable as a yield estimate. No drug-route yield was run.
- DRFP's saved result is an unrelated AstraZeneca reference benchmark. A candidate-route yield estimate would require exact reaction inputs, training-scope checks and applicability assessment; none was run in this screen.
- AiZynthFinder's ZINC `in_stock` flag means presence in that model stock snapshot only. It is neither current commercial availability nor a procurement/price check.
- Next, get WSL/Ubuntu running in an elevated session, resolve the Windows Home Docker support gap using the official Docker Engine Ubuntu repository path, and run ASKCOS, Parrot, then SynthEx sequentially. Then cross-check route chemistry and conditions, assess yield-model scope, and only later present a target-selection recommendation for user confirmation.

## Structure sources

- Propranolol, PubChem CID 4946: https://pubchem.ncbi.nlm.nih.gov/compound/4946
- Lidocaine, PubChem CID 3676: https://pubchem.ncbi.nlm.nih.gov/compound/3676
- Metoprolol, PubChem CID 4171: https://pubchem.ncbi.nlm.nih.gov/compound/4171
