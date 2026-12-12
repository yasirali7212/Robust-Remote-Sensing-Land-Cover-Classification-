# Robust Remote Sensing Land Cover Classification Under Atmospheric Occlusions

Repository for the BS Data Science research project: **"Robust Remote Sensing Land Cover Classification Under Atmospheric Occlusions via Attention Augmented Convolutional Networks"**.

## Important Scope & Scientific Notes
- **Best configuration in reported experiments:** **Configuration B** (13-band ResNet-18 + CBAM without consistency loss) outperforms Configuration A and substantially outperforms consistency-loss Configurations C and D across reported 3-seed results (seeds 7, 42, 123). **Configuration D is not the best-performing configuration.**
- **Reference baselines:** Clean-trained ResNet-18, ResNet-50, and VGG-16 are single-run clean-trained reference baselines, not matched cloud-augmented competitors.
- **Synthetic occlusions only:** Both the primary cloud-like occlusion procedure and the secondary Gaussian-blob + spectral-noise corruption are synthetic; no natural-cloud Sentinel-2 dataset validation or physical edge-device deployment was performed.
- **Split indices provenance:** Historical per-run split index files were not preserved separately in the repository; see `REPRODUCIBILITY.md` and `scripts/generate_splits.py` for deterministic 70% / 15% / 15% stratified split generation (`random_state=42`).

## Repository Structure
```text
Robust-Remote-Sensing-Land-Cover-Classification-/
├── README.md
├── REPRODUCIBILITY.md
├── requirements.txt
├── scripts/
│   └── generate_splits.py
├── EuroSAT_MS_C_D_ThreeSeed.ipynb
├── EuroSAT_MS_Seed7.ipynb
├── Robust_Satellite_Classification.ipynb
├── summary_mean_sd_wide.csv
├── test_results_by_seed.csv
├── test_results_mean_std.csv
└── training_history_20epochs.csv
```
