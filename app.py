"""Streamlit showcase for the public-safe Spotify clustering portfolio project."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from src.clustering import ORIGINAL_EVIDENCE
from src.data import (
    load_cluster_profiles,
    load_demo_assignments,
    load_model_summary,
)
from src.evaluation import original_method_comparison


def main() -> None:
    st.set_page_config(
        page_title="Spotify Audio-Feature Clustering Showcase",
        page_icon="🎧",
        layout="wide",
    )

    st.title("Spotify Audio-Feature Clustering for Playlist Exploration")
    st.caption(
        "Bootcamp showcase dashboard. It uses synthetic demonstration records and "
        "precomputed aggregate outputs. It does not redistribute the original course dataset."
    )

    assignments = load_demo_assignments()
    profiles = load_cluster_profiles()
    model_summary = load_model_summary()
    comparison = original_method_comparison()

    st.info(
        "Demonstration records — not original Spotify catalogue entries. "
        "The reported 5,235-track analysis, the 10-cluster final setup, the approximate "
        "0.2302 silhouette score, and the DBSCAN noise share come from the original local course workflow."
    )

    overview_section(model_summary)
    model_exploration_section(comparison)
    cluster_profiles_section(profiles)
    sample_tracks_section(assignments)
    dbscan_contrast_section()
    limitations_section()


def overview_section(model_summary: pd.DataFrame) -> None:
    st.header("Overview")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Original analysed rows", f"{ORIGINAL_EVIDENCE.original_track_count:,}")
    with col2:
        st.metric("Final showcase model", ORIGINAL_EVIDENCE.final_model)
    with col3:
        st.metric("Final cluster count", ORIGINAL_EVIDENCE.final_cluster_count)

    st.write(
        "This project explored whether Spotify-style audio features can produce useful "
        "catalogue segments for playlist exploration. The final public showcase centers on "
        "a Bisecting K-Means workflow and a dashboard that explains cluster profiles and limitations."
    )
    with st.expander("Public model summary"):
        st.dataframe(model_summary, use_container_width=True, hide_index=True)


def model_exploration_section(comparison: pd.DataFrame) -> None:
    st.header("Model Exploration")
    left, right = st.columns([1.2, 1])
    with left:
        st.markdown(
            f"""
            **Selected final workflow from the original course analysis**

            - Model: `{ORIGINAL_EVIDENCE.final_model}`
            - Clusters: `{ORIGINAL_EVIDENCE.final_cluster_count}`
            - Scaler: `{ORIGINAL_EVIDENCE.final_scaler}`
            - Initialisation: `{ORIGINAL_EVIDENCE.final_init}`
            - Bisection strategy: `{ORIGINAL_EVIDENCE.final_strategy}`
            - Random state: `{ORIGINAL_EVIDENCE.final_random_state}`
            - `n_init`: `{ORIGINAL_EVIDENCE.final_n_init}`
            - Saved original silhouette score: `~{ORIGINAL_EVIDENCE.final_silhouette:.4f}`
            """
        )
        st.write(
            "The silhouette score indicates modest separation rather than strong separation. "
            "That is expected in music data where characteristics overlap. Internal clustering "
            "metrics do not measure playlist enjoyment or recommendation quality."
        )
    with right:
        st.dataframe(comparison, use_container_width=True, hide_index=True)


def cluster_profiles_section(profiles: pd.DataFrame) -> None:
    st.header("Cluster Profiles")

    bar_chart = px.bar(
        profiles,
        x="cluster_id",
        y="n_tracks",
        title="Synthetic demonstration cluster sizes",
        labels={"cluster_id": "Cluster ID", "n_tracks": "Track count"},
    )
    st.plotly_chart(bar_chart, use_container_width=True)

    feature_columns = [
        "danceability",
        "energy",
        "speechiness",
        "acousticness",
        "instrumentalness",
        "liveness",
        "valence",
        "tempo",
    ]
    long_df = profiles.melt(
        id_vars=["cluster_id", "profile_description"],
        value_vars=feature_columns,
        var_name="feature",
        value_name="value",
    )
    heatmap_df = long_df.pivot(index="feature", columns="cluster_id", values="value")
    heatmap = px.imshow(
        heatmap_df,
        aspect="auto",
        color_continuous_scale="Viridis",
        title="Synthetic demonstration mean feature profiles",
    )
    st.plotly_chart(heatmap, use_container_width=True)

    selected_cluster = st.selectbox(
        "Select a cluster",
        options=profiles["cluster_id"].tolist(),
        format_func=lambda value: f"Cluster {value}",
    )
    selected_row = profiles.loc[profiles["cluster_id"] == selected_cluster].iloc[0]
    st.markdown(f"**Neutral interpretation:** {selected_row['profile_description']}")
    st.dataframe(
        profiles.loc[profiles["cluster_id"] == selected_cluster],
        use_container_width=True,
        hide_index=True,
    )


def sample_tracks_section(assignments: pd.DataFrame) -> None:
    st.header("Sample Tracks")
    st.caption("Demonstration records — not original Spotify catalogue entries.")

    selected_cluster = st.selectbox(
        "Select a demonstration cluster for sample rows",
        options=sorted(assignments["cluster_id"].unique()),
        format_func=lambda value: f"Cluster {value}",
        key="sample_cluster",
    )
    sample = (
        assignments.loc[assignments["cluster_id"] == selected_cluster]
        .head(10)
        .drop(columns=["intended_cluster_id"])
    )
    st.dataframe(sample, use_container_width=True, hide_index=True)


def dbscan_contrast_section() -> None:
    st.header("DBSCAN Contrast")
    st.write(
        f"In the original explored DBSCAN configuration, approximately "
        f"{ORIGINAL_EVIDENCE.dbscan_noise_share_percent:.2f}% of the catalogue was labelled as noise. "
        "That made the tested setup unsuitable for complete catalogue segmentation, but it was still "
        "useful evidence: density-based clustering was not a good fit for the full-catalogue objective "
        "under that preprocessing and parameter choice."
    )


def limitations_section() -> None:
    st.header("Limitations")
    st.markdown(
        """
        - The original dataset was provided through the WBS Coding School learning management system, but the original source and redistribution licence were not documented.
        - The dashboard uses synthetic demonstration data, not the original private track-level catalogue.
        - The original silhouette score is modest and does not measure playlist enjoyment.
        - Audio-feature similarity is only a proxy for playlist suitability.
        - The original exploratory comparisons used partly different preprocessing choices, so they should not be read as a controlled benchmark.
        - There is no live Spotify API integration and no recommendation-system evaluation.
        - The project is a bootcamp showcase, not a production recommendation system.
        """
    )


if __name__ == "__main__":
    main()
