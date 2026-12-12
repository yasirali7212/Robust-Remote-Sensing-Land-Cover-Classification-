# Reproducibility & Split Provenance

## Random Seeds & Split Procedure
- Experimental multi-seed configurations A–D use random seeds `7`, `42`, and `123`.
- The dataset split documented in the notebooks and methodology is a stratified **70% train / 15% validation / 15% test** split (`18,900` / `4,050` / `4,050` tiles) with `random_state=42`.
- Because historical per-run split files were not preserved separately in the repository, `scripts/generate_splits.py` deterministically generates a 70%/15%/15% stratified split (`random_state=42`) from a local `EuroSAT_MS` directory and saves a JSON manifest (`splits_generated_seed42.json`) for future runs. Newly generated split manifests should not be claimed as identical to historical unpreserved split files unless verified against matching file lists.

## CSV Result Files
- `summary_mean_sd_wide.csv`: Wide-format summary of mean and standard deviation metrics.
- `test_results_by_seed.csv`: Per-seed evaluation metrics.
- `test_results_mean_std.csv`: Aggregated mean and standard deviation test metrics.
- `training_history_20epochs.csv`: Recorded epoch-level training history.
