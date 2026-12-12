import argparse
import glob
import json
import os
from sklearn.model_selection import train_test_split


def main():
    parser = argparse.ArgumentParser(description="Deterministic 70/15/15 stratified split generator for EuroSAT_MS.")
    parser.add_argument("--data-dir", required=True, help="Path to extracted EuroSAT_MS directory containing class folders.")
    parser.add_argument("--output", default="splits_generated_seed42.json", help="Output JSON manifest path.")
    parser.add_argument("--seed", type=int, default=42, help="Random seed for stratified splitting (default: 42).")
    args = parser.parse_args()

    class_dirs = sorted([d for d in os.listdir(args.data_dir) if os.path.isdir(os.path.join(args.data_dir, d))])
    all_files = []
    for c in class_dirs:
        all_files.extend(glob.glob(os.path.join(args.data_dir, c, "*.tif")))
    all_files = sorted(all_files)
    labels = [os.path.basename(os.path.dirname(f)) for f in all_files]

    train_files, temp_files, _, temp_labels = train_test_split(
        all_files, labels, test_size=0.30, stratify=labels, random_state=args.seed
    )
    val_files, test_files = train_test_split(
        temp_files, test_size=0.50, stratify=temp_labels, random_state=args.seed
    )

    manifest = {
        "seed": args.seed,
        "split_ratios": {"train": 0.70, "val": 0.15, "test": 0.15},
        "counts": {"train": len(train_files), "val": len(val_files), "test": len(test_files)},
        "train": train_files,
        "val": val_files,
        "test": test_files,
    }
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    print(f"Saved split manifest to {args.output}: train={len(train_files)}, val={len(val_files)}, test={len(test_files)}")


if __name__ == "__main__":
    main()
