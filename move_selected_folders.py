#!/usr/bin/env python3
"""
Move specific training folders into their corresponding testing directories.

Usage:
  Dry run (default):
    python3 move_selected_folders.py

  Actually perform moves:
    python3 move_selected_folders.py --run

  Overwrite existing destination folders if they already exist:
    python3 move_selected_folders.py --run --overwrite
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path
from typing import List, Dict


def move_folder(src: Path, dest_base: Path, *, dry_run: bool, overwrite: bool) -> None:
    src_path = src.resolve()
    dest_base_path = dest_base.resolve()
    dest_path = dest_base_path / src_path.name

    if not src_path.exists():
        print(f"[SKIP] Source not found: {src_path}")
        return

    if dry_run:
        print(f"[DRY-RUN] Would move {src_path} -> {dest_path}")
        return

    try:
        dest_base_path.mkdir(parents=True, exist_ok=True)
    except Exception as e:
        print(f"[ERROR] Failed to create destination base {dest_base_path}: {e}", file=sys.stderr)
        return

    if dest_path.exists():
        if not overwrite:
            print(f"[SKIP] Destination exists: {dest_path} (use --overwrite to replace)")
            return
        try:
            if dest_path.is_dir() and not dest_path.is_symlink():
                shutil.rmtree(dest_path)
            else:
                dest_path.unlink()
            print(f"[INFO] Existing destination removed: {dest_path}")
        except Exception as e:
            print(f"[ERROR] Failed to remove existing destination {dest_path}: {e}", file=sys.stderr)
            return

    try:
        # Move into the destination base directory (keeps the source basename)
        shutil.move(str(src_path), str(dest_base_path))
        print(f"[MOVED] {src_path} -> {dest_path}")
    except Exception as e:
        print(f"[ERROR] Failed to move {src_path} -> {dest_path}: {e}", file=sys.stderr)


def build_moves_plan() -> List[Dict[str, List[Path] | Path]]:
    """Define the exact move operations requested."""
    return [
        {
            "dest_base": Path(
                "/bml/ashwin/CryoET/train_test_dataset/Testing_on_shrec_20_21_CryoPortal_MaxPlanck_wo_augment/Grids_64_normalized/class_mask_multiclass_standardized_across_MaxPlanck_nonzero_grid_masks/"
            ),
            "sources": [
                Path(
                    "/bml/ashwin/CryoET/train_test_dataset/Training_on_shrec_20_21_CryoPortal_MaxPlanck_wo_augment/Grids_64_normalized/class_mask_multiclass_standardized_across_MaxPlanck_nonzero_grid_masks/MaxPlanck_model_r9_08"
                ),
                Path(
                    "/bml/ashwin/CryoET/train_test_dataset/Training_on_shrec_20_21_CryoPortal_MaxPlanck_wo_augment/Grids_64_normalized/class_mask_multiclass_standardized_across_MaxPlanck_nonzero_grid_masks/MaxPlanck_model_r1_08"
                ),
                Path(
                    "/bml/ashwin/CryoET/train_test_dataset/Training_on_shrec_20_21_CryoPortal_MaxPlanck_wo_augment/Grids_64_normalized/class_mask_multiclass_standardized_across_MaxPlanck_nonzero_grid_masks/MaxPlanck_model_r11_08"
                ),
                Path(
                    "/bml/ashwin/CryoET/train_test_dataset/Training_on_shrec_20_21_CryoPortal_MaxPlanck_wo_augment/Grids_64_normalized/class_mask_multiclass_standardized_across_MaxPlanck_nonzero_grid_masks/MaxPlanck_model_r10_08"
                ),
            ],
        },
        {
            "dest_base": Path(
                "/bml/ashwin/CryoET/train_test_dataset/Testing_on_shrec_20_21_CryoPortal_MaxPlanck_wo_augment/Grids_64_normalized/class_mask_multiclass_standardized_across_CryoETPortal_nonzero_grid_masks/"
            ),
            "sources": [
                Path(
                    "/bml/ashwin/CryoET/train_test_dataset/Training_on_shrec_20_21_CryoPortal_MaxPlanck_wo_augment/Grids_64_normalized/class_mask_multiclass_standardized_across_CryoETPortal_nonzero_grid_masks/CryoETPortal_model_26"
                ),
                Path(
                    "/bml/ashwin/CryoET/train_test_dataset/Training_on_shrec_20_21_CryoPortal_MaxPlanck_wo_augment/Grids_64_normalized/class_mask_multiclass_standardized_across_CryoETPortal_nonzero_grid_masks/CryoETPortal_model_25"
                ),
                Path(
                    "/bml/ashwin/CryoET/train_test_dataset/Training_on_shrec_20_21_CryoPortal_MaxPlanck_wo_augment/Grids_64_normalized/class_mask_multiclass_standardized_across_CryoETPortal_nonzero_grid_masks/CryoETPortal_model_24"
                ),
            ],
        },
        {
            "dest_base": Path(
                "/bml/ashwin/CryoET/train_test_dataset/Testing_on_shrec_20_21_CryoPortal_MaxPlanck_wo_augment/Grids_64_normalized/class_mask_multiclass_standardized_across_shrec_2020_nonzero_grid_masks/"
            ),
            "sources": [
                Path(
                    "/bml/ashwin/CryoET/train_test_dataset/Training_on_shrec_20_21_CryoPortal_MaxPlanck_wo_augment/Grids_64_normalized/class_mask_multiclass_standardized_across_shrec_2020_nonzero_grid_masks/shrec_2020_model_9"
                ),
            ],
        },
        {
            "dest_base": Path(
                "/bml/ashwin/CryoET/train_test_dataset/Testing_on_shrec_20_21_CryoPortal_MaxPlanck_wo_augment/Grids_64_normalized/class_mask_multiclass_standardized_across_shrec_2021_nonzero_grid_masks/"
            ),
            "sources": [
                Path(
                    "/bml/ashwin/CryoET/train_test_dataset/Training_on_shrec_20_21_CryoPortal_MaxPlanck_wo_augment/Grids_64_normalized/class_mask_multiclass_standardized_across_shrec_2021_nonzero_grid_masks/shrec_2021_model_9"
                ),
            ],
        },
    ]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Move specified training folders into their testing directories."
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--run",
        action="store_true",
        help="Perform the moves (default behavior is dry-run).",
    )
    group.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview actions without making changes (default).",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing destination folders if they already exist.",
    )

    args = parser.parse_args()
    dry_run = not args.run  # Default to dry-run unless --run is provided

    print(f"Dry-run: {dry_run} | Overwrite: {args.overwrite}")

    plan = build_moves_plan()
    for entry in plan:
        dest_base = entry["dest_base"]
        for src in entry["sources"]:
            move_folder(src, dest_base, dry_run=dry_run, overwrite=args.overwrite)


if __name__ == "__main__":
    main()
