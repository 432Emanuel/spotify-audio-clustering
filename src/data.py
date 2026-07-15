"""Data loading and validation helpers for the public-safe showcase."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from .clustering import FEATURE_COLUMNS, validate_feature_columns

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"
ASSETS_DIR = PROJECT_ROOT / "assets"


def load_demo_tracks() -> pd.DataFrame:
    """Load the synthetic demonstration dataset."""

    path = DATA_DIR / "demo_tracks.csv"
    if not path.exists():
        raise FileNotFoundError(
            "Missing data/demo_tracks.csv. Run `python -m src.demo_data` from the repository root."
        )
    frame = pd.read_csv(path)
    validate_feature_columns(frame.columns)
    return frame


def load_demo_assignments() -> pd.DataFrame:
    """Load synthetic per-track cluster assignments."""

    path = OUTPUTS_DIR / "demo_cluster_assignments.csv"
    if not path.exists():
        raise FileNotFoundError(
            "Missing outputs/demo_cluster_assignments.csv. Run `python -m src.demo_data` from the repository root."
        )
    frame = pd.read_csv(path)
    required = {"cluster_id", "track_name", "artist_name", "is_synthetic", *FEATURE_COLUMNS}
    missing = sorted(required.difference(frame.columns))
    if missing:
        raise ValueError(
            "outputs/demo_cluster_assignments.csv is missing required columns: "
            + ", ".join(missing)
        )
    return frame


def load_cluster_profiles() -> pd.DataFrame:
    """Load aggregated cluster profiles."""

    path = OUTPUTS_DIR / "cluster_profiles.csv"
    if not path.exists():
        raise FileNotFoundError(
            "Missing outputs/cluster_profiles.csv. Run `python -m src.demo_data` from the repository root."
        )
    return pd.read_csv(path)


def load_model_summary() -> pd.DataFrame:
    """Load the public model-summary table."""

    path = OUTPUTS_DIR / "model_summary.csv"
    if not path.exists():
        raise FileNotFoundError(
            "Missing outputs/model_summary.csv. Run `python -m src.demo_data` from the repository root."
        )
    return pd.read_csv(path)

