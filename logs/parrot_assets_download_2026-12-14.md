# Parrot model asset retrieval

Date: 2026-12-14 (Asia/Seoul)

- Official source clone: `models/Parrot`, commit `0fb2325567e21011589641544e32427c8244e2a9`.
- The first download attempt used the DRFP environment, which did not include `requests`; it failed before any verified archive was extracted. The authorized retry used `.venv/yieldbert` and completed all five official Google Drive downloads. No API key, account login, or payment was used.
- `skill/synthesis-report/scripts/extract_parrot_archives.py` checked ZIP paths before extraction; all archives passed CRC validation and no path traversal entries were found.
- Total compressed bytes: 832,948,350. Total expanded bytes: 2,992,744,485. Each archive was below the authorized 5 GB individual-file limit.
- `logs/parrot_assets_manifest.json` records each archive ID, SHA-256, compressed and expanded sizes, extracted file count, and verification status.

## Asset roles

- `outputs/Parrot_train_in_USPTO_Condition_enhance/`: fine-tuned condition-prediction checkpoint and tokenizer files; it includes model weights, optimizer/scheduler/training state, and evaluation metadata.
- `outputs/best_rcm_model_pretrain/` and `outputs/best_mlm_uspto_pretrain/`: reaction-center and masked-language pretraining checkpoints, including weights and training state.
- `dataset/source_dataset/USPTO_condition_final/` and `dataset/pretrain_data/`: data used for condition modeling and pretraining. These are upstream assets and must remain excluded from project Git.
- `dataset/pretrain_data/` includes `rxn_center_modeling.pkl`; this is training/pretraining data, not a runtime model checkpoint.

## Current execution state

Assets are downloaded and locally integrity-checked. Parrot has not been executed. Its checked-in CPU environment targets Linux, Python 3.7.15, and PyTorch 1.13.1. Execution remains pending WSL2 Ubuntu setup; no system installation or restart was performed.

## Attempts and errors

- Failed attempt: DRFP venv lacked the `requests` package required by the fetch helper. Resolved by rerunning the helper in the already provisioned Yield-BERT environment.
- Extraction completed with zero CRC failures and zero unsafe paths. No retry was necessary after the successful run.
