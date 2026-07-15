"""Generate deterministic synthetic demo data and public-safe outputs."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import BisectingKMeans
from sklearn.preprocessing import MinMaxScaler

from .clustering import (
    FEATURE_COLUMNS,
    ORIGINAL_EVIDENCE,
    clamp_feature_frame,
    cluster_profiles,
    feature_profile_long,
)
from .evaluation import original_method_comparison, public_model_summary

RANDOM_SEED = 42
TRACKS_PER_CLUSTER = 24

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"
ASSETS_DIR = PROJECT_ROOT / "assets"

DEMO_CLUSTER_CENTERS = [
    {"danceability": 0.83, "energy": 0.84, "speechiness": 0.08, "acousticness": 0.12, "instrumentalness": 0.03, "liveness": 0.22, "valence": 0.74, "tempo": 136.0},
    {"danceability": 0.71, "energy": 0.63, "speechiness": 0.11, "acousticness": 0.25, "instrumentalness": 0.08, "liveness": 0.18, "valence": 0.58, "tempo": 122.0},
    {"danceability": 0.54, "energy": 0.34, "speechiness": 0.05, "acousticness": 0.78, "instrumentalness": 0.16, "liveness": 0.15, "valence": 0.46, "tempo": 88.0},
    {"danceability": 0.47, "energy": 0.49, "speechiness": 0.06, "acousticness": 0.64, "instrumentalness": 0.71, "liveness": 0.19, "valence": 0.31, "tempo": 96.0},
    {"danceability": 0.61, "energy": 0.77, "speechiness": 0.29, "acousticness": 0.09, "instrumentalness": 0.02, "liveness": 0.27, "valence": 0.69, "tempo": 144.0},
    {"danceability": 0.38, "energy": 0.27, "speechiness": 0.07, "acousticness": 0.83, "instrumentalness": 0.04, "liveness": 0.12, "valence": 0.25, "tempo": 76.0},
    {"danceability": 0.66, "energy": 0.56, "speechiness": 0.42, "acousticness": 0.18, "instrumentalness": 0.01, "liveness": 0.24, "valence": 0.51, "tempo": 110.0},
    {"danceability": 0.44, "energy": 0.69, "speechiness": 0.09, "acousticness": 0.31, "instrumentalness": 0.46, "liveness": 0.49, "valence": 0.41, "tempo": 128.0},
    {"danceability": 0.76, "energy": 0.52, "speechiness": 0.13, "acousticness": 0.22, "instrumentalness": 0.06, "liveness": 0.34, "valence": 0.82, "tempo": 118.0},
    {"danceability": 0.29, "energy": 0.58, "speechiness": 0.04, "acousticness": 0.52, "instrumentalness": 0.81, "liveness": 0.21, "valence": 0.18, "tempo": 102.0},
]

FICTIONAL_TRACK_WORDS = [
    "Aurora", "Transit", "Signal", "Velvet", "Static", "Canvas", "Ember", "Harbor",
    "Orbit", "Afterglow", "Parade", "Circuit", "Horizon", "Cascade", "Echo", "Lattice",
    "Neon", "Lantern", "Pulse", "Frame",
]
FICTIONAL_ARTIST_WORDS = [
    "Northbound", "Paper Coast", "Glass Avenue", "Metric Bloom", "Lowline Echoes",
    "Signal Picnic", "Silver District", "Parallel Seasons", "Quiet Voltage", "Tin Atlas",
]


def build_demo_tracks() -> pd.DataFrame:
    """Create a deterministic synthetic catalogue with plausible feature ranges."""

    rng = np.random.default_rng(RANDOM_SEED)
    rows: list[dict[str, object]] = []
    for cluster_id, center in enumerate(DEMO_CLUSTER_CENTERS):
        for local_index in range(TRACKS_PER_CLUSTER):
            feature_values = {
                feature: rng.normal(loc=center[feature], scale=_feature_scale(feature))
                for feature in FEATURE_COLUMNS
            }
            row = {
                "track_name": f"{FICTIONAL_TRACK_WORDS[(cluster_id + local_index) % len(FICTIONAL_TRACK_WORDS)]} Sketch {cluster_id + 1:02d}-{local_index + 1:02d}",
                "artist_name": f"{FICTIONAL_ARTIST_WORDS[(cluster_id * 3 + local_index) % len(FICTIONAL_ARTIST_WORDS)]}",
                "source_label": "synthetic demonstration record",
                "is_synthetic": True,
                "intended_cluster_id": cluster_id,
            }
            row.update(feature_values)
            rows.append(row)
    demo_df = pd.DataFrame(rows)
    demo_df[FEATURE_COLUMNS] = clamp_feature_frame(demo_df[FEATURE_COLUMNS])
    return demo_df


def run_demo_clustering(demo_df: pd.DataFrame) -> pd.DataFrame:
    """Apply the public showcase clustering workflow to synthetic data."""

    scaler = MinMaxScaler()
    scaled = scaler.fit_transform(demo_df[FEATURE_COLUMNS])
    model = BisectingKMeans(
        n_clusters=ORIGINAL_EVIDENCE.final_cluster_count,
        random_state=ORIGINAL_EVIDENCE.final_random_state,
        init=ORIGINAL_EVIDENCE.final_init,
        bisecting_strategy=ORIGINAL_EVIDENCE.final_strategy,
        n_init=ORIGINAL_EVIDENCE.final_n_init,
    )
    labels = model.fit_predict(scaled)
    assignments = demo_df.copy()
    assignments["cluster_id"] = labels
    assignments["demo_note"] = (
        "Synthetic demonstration record — not original Spotify catalogue data."
    )
    assignments["cluster_interpretation"] = ""
    return assignments


def _feature_scale(feature: str) -> float:
    """Return a conservative noise scale for synthetic feature generation."""

    scales = {
        "danceability": 0.06,
        "energy": 0.07,
        "speechiness": 0.05,
        "acousticness": 0.08,
        "instrumentalness": 0.09,
        "liveness": 0.07,
        "valence": 0.08,
        "tempo": 9.0,
    }
    return scales[feature]


def write_public_files() -> None:
    """Generate public-safe data, outputs, and analytical assets."""

    DATA_DIR.mkdir(exist_ok=True)
    OUTPUTS_DIR.mkdir(exist_ok=True)
    ASSETS_DIR.mkdir(exist_ok=True)

    demo_df = build_demo_tracks()
    assignments = run_demo_clustering(demo_df)
    profiles = cluster_profiles(assignments)

    profile_lookup = profiles.set_index("cluster_id")["profile_description"]
    assignments["cluster_interpretation"] = assignments["cluster_id"].map(profile_lookup)

    demo_df.to_csv(DATA_DIR / "demo_tracks.csv", index=False)
    assignments.to_csv(OUTPUTS_DIR / "demo_cluster_assignments.csv", index=False)
    profiles.to_csv(OUTPUTS_DIR / "cluster_profiles.csv", index=False)
    public_model_summary().to_csv(OUTPUTS_DIR / "model_summary.csv", index=False)

    _write_cluster_size_chart(profiles, ASSETS_DIR / "cluster_sizes.png")
    _write_cluster_profile_heatmap(profiles, ASSETS_DIR / "cluster_profiles.png")
    _write_method_comparison_chart(ASSETS_DIR / "model_comparison.png")


def _write_cluster_size_chart(profiles: pd.DataFrame, output_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(
        profiles["cluster_id"].astype(str),
        profiles["n_tracks"],
        color="#2b6cb0",
        edgecolor="white",
    )
    ax.set_title("Synthetic Demo Cluster Sizes")
    ax.set_xlabel("Cluster ID")
    ax.set_ylabel("Track count")
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180)
    plt.close(fig)


def _write_cluster_profile_heatmap(profiles: pd.DataFrame, output_path: Path) -> None:
    long_df = feature_profile_long(profiles)
    plot_df = (
        long_df.pivot(index="feature", columns="cluster_id", values="value")
        .loc[FEATURE_COLUMNS]
    )
    fig, ax = plt.subplots(figsize=(11, 6))
    image = ax.imshow(plot_df.values, aspect="auto", cmap="viridis")
    ax.set_xticks(range(len(plot_df.columns)))
    ax.set_xticklabels(plot_df.columns)
    ax.set_yticks(range(len(plot_df.index)))
    ax.set_yticklabels(plot_df.index)
    ax.set_title("Synthetic Demo Cluster Profiles")
    for row_index in range(plot_df.shape[0]):
        for col_index in range(plot_df.shape[1]):
            ax.text(
                col_index,
                row_index,
                f"{plot_df.iloc[row_index, col_index]:.2f}",
                ha="center",
                va="center",
                color="white" if plot_df.iloc[row_index, col_index] < 0.6 else "black",
                fontsize=8,
            )
    fig.colorbar(image, ax=ax, fraction=0.035, pad=0.02)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180)
    plt.close(fig)


def _write_method_comparison_chart(output_path: Path) -> None:
    comparison = original_method_comparison()
    retained_map = {"Yes": 1, "Contrast only": 0.5, "No": 0}
    score = comparison["retained_for_showcase"].map(retained_map)
    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.barh(comparison["method"], score, color=["#4a5568", "#dd6b20", "#4a5568", "#2f855a"])
    ax.set_title("Explored Methods in the Final Showcase Narrative")
    ax.set_xlabel("Showcase emphasis")
    ax.set_xlim(0, 1.1)
    ax.set_xticks([0, 0.5, 1.0])
    ax.set_xticklabels(["Background", "Contrast", "Primary"])
    for index, method in enumerate(comparison["method"]):
        ax.text(score.iloc[index] + 0.03, index, comparison["retained_for_showcase"].iloc[index], va="center")
    fig.tight_layout()
    fig.savefig(output_path, dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    write_public_files()
