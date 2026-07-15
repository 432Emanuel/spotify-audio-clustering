"""Clustering-related helpers for the public showcase."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

import pandas as pd

FEATURE_COLUMNS = [
    "danceability",
    "energy",
    "speechiness",
    "acousticness",
    "instrumentalness",
    "liveness",
    "valence",
    "tempo",
]

FEATURE_BOUNDS = {
    "danceability": (0.0, 1.0),
    "energy": (0.0, 1.0),
    "speechiness": (0.0, 1.0),
    "acousticness": (0.0, 1.0),
    "instrumentalness": (0.0, 1.0),
    "liveness": (0.0, 1.0),
    "valence": (0.0, 1.0),
    "tempo": (40.0, 210.0),
}

PROFILE_FEATURES = [
    "danceability",
    "energy",
    "speechiness",
    "acousticness",
    "instrumentalness",
    "liveness",
    "valence",
]


@dataclass(frozen=True)
class ClusterEvidence:
    """Original-course evidence retained for honest public reporting."""

    original_track_count: int = 5235
    final_model: str = "Bisecting K-Means"
    final_cluster_count: int = 10
    final_scaler: str = "MinMaxScaler"
    final_init: str = "k-means++"
    final_strategy: str = "largest_cluster"
    final_random_state: int = 42
    final_n_init: int = 10
    final_silhouette: float = 0.2302
    dbscan_noise_share: float = 0.6638
    dbscan_noise_share_percent: float = 66.38


ORIGINAL_EVIDENCE = ClusterEvidence()


def clamp_feature_frame(frame: pd.DataFrame) -> pd.DataFrame:
    """Clip feature values into plausible audio-feature ranges."""

    result = frame.copy()
    for column, (lower, upper) in FEATURE_BOUNDS.items():
        result[column] = result[column].clip(lower=lower, upper=upper)
    return result


def cluster_profiles(assignments: pd.DataFrame) -> pd.DataFrame:
    """Aggregate feature means and cluster sizes for demo assignments."""

    grouped = (
        assignments.groupby("cluster_id", as_index=False)
        .agg(
            n_tracks=("track_name", "count"),
            danceability=("danceability", "mean"),
            energy=("energy", "mean"),
            speechiness=("speechiness", "mean"),
            acousticness=("acousticness", "mean"),
            instrumentalness=("instrumentalness", "mean"),
            liveness=("liveness", "mean"),
            valence=("valence", "mean"),
            tempo=("tempo", "mean"),
        )
        .sort_values("cluster_id")
        .reset_index(drop=True)
    )
    grouped["profile_description"] = grouped.apply(describe_cluster_profile, axis=1)
    return grouped


def describe_cluster_profile(row: pd.Series) -> str:
    """Create a neutral interpretation from aggregate feature values."""

    traits: list[str] = []
    if row["energy"] >= 0.68:
        traits.append("high energy")
    elif row["energy"] <= 0.38:
        traits.append("low energy")
    else:
        traits.append("mid-energy")

    if row["danceability"] >= 0.66:
        traits.append("high danceability")
    elif row["danceability"] <= 0.42:
        traits.append("lower danceability")

    if row["acousticness"] >= 0.62:
        traits.append("acoustic-leaning")
    elif row["acousticness"] <= 0.25:
        traits.append("less acoustic")

    if row["instrumentalness"] >= 0.55:
        traits.append("higher instrumentalness")

    if row["speechiness"] >= 0.35:
        traits.append("speech-heavy")
    elif row["speechiness"] <= 0.08:
        traits.append("low speechiness")

    if row["valence"] >= 0.62:
        traits.append("more positive mood")
    elif row["valence"] <= 0.35:
        traits.append("lower valence mood")

    tempo = row["tempo"]
    if tempo >= 135:
        traits.append("faster tempo")
    elif tempo <= 95:
        traits.append("slower tempo")

    if row["liveness"] >= 0.42:
        traits.append("higher liveness")

    return ", ".join(traits[:4])


def feature_profile_long(cluster_profile_df: pd.DataFrame) -> pd.DataFrame:
    """Return profiles in long form for plotting."""

    long_df = cluster_profile_df.melt(
        id_vars=["cluster_id", "n_tracks", "profile_description"],
        value_vars=FEATURE_COLUMNS,
        var_name="feature",
        value_name="value",
    )
    return long_df


def validate_feature_columns(columns: Iterable[str]) -> None:
    """Raise a helpful error if required feature columns are missing."""

    missing = [column for column in FEATURE_COLUMNS if column not in columns]
    if missing:
        raise ValueError(
            "Missing required audio-feature columns: " + ", ".join(sorted(missing))
        )

