"""Evaluation and evidence tables for the public showcase."""

from __future__ import annotations

import pandas as pd

from .clustering import ORIGINAL_EVIDENCE


def original_method_comparison() -> pd.DataFrame:
    """Return a compact learning-oriented summary of explored methods."""

    rows = [
        {
            "method": "K-Means",
            "assigns_every_track": "Yes",
            "requires_cluster_count": "Yes",
            "many_outliers": "No",
            "interpretability": "Moderate",
            "retained_for_showcase": "No",
            "evidence_note": (
                "Explored in the original course workflow. Produces complete assignments "
                "but was not retained as the final public showcase model."
            ),
        },
        {
            "method": "DBSCAN",
            "assigns_every_track": "No",
            "requires_cluster_count": "No",
            "many_outliers": "Yes",
            "interpretability": "Context dependent",
            "retained_for_showcase": "Contrast only",
            "evidence_note": (
                f"Original explored setup marked about {ORIGINAL_EVIDENCE.dbscan_noise_share_percent:.2f}% "
                "of tracks as noise, which made it unsuitable for complete catalogue segmentation."
            ),
        },
        {
            "method": "Agglomerative Clustering",
            "assigns_every_track": "Yes",
            "requires_cluster_count": "Yes",
            "many_outliers": "No",
            "interpretability": "Moderate",
            "retained_for_showcase": "No",
            "evidence_note": (
                "Useful for exploring hierarchical structure, but the showcase centers on the "
                "Bisecting K-Means workflow."
            ),
        },
        {
            "method": "Bisecting K-Means",
            "assigns_every_track": "Yes",
            "requires_cluster_count": "Yes",
            "many_outliers": "No",
            "interpretability": "Good for exploratory segmentation",
            "retained_for_showcase": "Yes",
            "evidence_note": (
                f"Selected in the original local analysis with {ORIGINAL_EVIDENCE.final_cluster_count} "
                f"clusters and a saved silhouette score of about {ORIGINAL_EVIDENCE.final_silhouette:.4f}."
            ),
        },
    ]
    return pd.DataFrame(rows)


def public_model_summary() -> pd.DataFrame:
    """Return a combined summary of original evidence and demo usage."""

    rows = [
        {
            "metric": "original_dataset_rows",
            "value": ORIGINAL_EVIDENCE.original_track_count,
            "scope": "Original course evidence",
            "note": "Private course dataset, not redistributed in this repository.",
        },
        {
            "metric": "original_final_model",
            "value": ORIGINAL_EVIDENCE.final_model,
            "scope": "Original course evidence",
            "note": "Selected workflow retained for the public showcase.",
        },
        {
            "metric": "original_final_clusters",
            "value": ORIGINAL_EVIDENCE.final_cluster_count,
            "scope": "Original course evidence",
            "note": "Ten-cluster exploratory catalogue segmentation.",
        },
        {
            "metric": "original_final_silhouette",
            "value": ORIGINAL_EVIDENCE.final_silhouette,
            "scope": "Original course evidence",
            "note": "Modest separation; not a measure of playlist enjoyment.",
        },
        {
            "metric": "original_dbscan_noise_share_percent",
            "value": ORIGINAL_EVIDENCE.dbscan_noise_share_percent,
            "scope": "Original course evidence",
            "note": "Used as a contrast result for the tested density-based setup.",
        },
        {
            "metric": "public_demo_data",
            "value": "Synthetic",
            "scope": "Public reproducible demo",
            "note": "Synthetic records support dashboard and notebook execution without redistributing course data.",
        },
    ]
    return pd.DataFrame(rows)

