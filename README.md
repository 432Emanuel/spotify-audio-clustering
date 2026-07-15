# Spotify Audio-Feature Clustering

## Overview

This repository presents a curated bootcamp showcase built from a larger local Spotify clustering project. The original work explored whether track-level audio features could support **catalogue segmentation for playlist exploration**, not whether clustering could replace music curation or act as a production recommendation system.

The strongest defensible story from the original local analysis is retained here: several clustering approaches were explored, and the final showcase centers on a **ten-cluster Bisecting K-Means workflow** plus a Streamlit dashboard for inspecting cluster profiles, sample synthetic tracks, and project limitations. The public repository is intentionally careful about claims, reproducibility, and data provenance.

Because the original course dataset came through the WBS Coding School learning management system and its original source and redistribution licence were not documented, this repository does **not** redistribute the raw course data or original track-level exports. Instead, it includes a deterministic synthetic demo dataset so the notebook and dashboard remain runnable.

## Portfolio Summary

- Original local course dataset size: **5,235 tracks**
- Explored methods:
  - K-Means
  - DBSCAN
  - Agglomerative Clustering
  - Bisecting K-Means
- Final retained workflow from the original analysis:
  - **Bisecting K-Means**
  - **10 clusters**
  - **MinMaxScaler**
  - **8 selected audio features**
  - **`init='k-means++'`**
  - **`bisecting_strategy='largest_cluster'`**
- Saved original silhouette score: **approximately 0.2302**
- Original explored DBSCAN noise share: **approximately 66.38%**
- Public dashboard: **Streamlit app using synthetic demo data and precomputed aggregate outputs**

## Why This Project

The project was useful as a learning exercise because it sits at the intersection of:

- exploratory unsupervised learning
- feature preprocessing for distance-based models
- tradeoffs between cluster coverage and interpretability
- careful communication of model limitations
- dashboard design for technical storytelling

The use case here is intentionally narrow and fictional: **playlist exploration through audio-feature-based catalogue segments**. The project does not claim playlist quality, recommendation performance, or real-world user value.

## Project Workflow

Course dataset
→ column cleanup and feature selection
→ scaling and exploratory clustering
→ learning-oriented method comparison
→ final Bisecting K-Means interpretation
→ precomputed dashboard outputs and synthetic public demo

## Models Explored

| Method | Assigns every track? | Needs predefined cluster count? | Outlier-heavy under explored setup? | Retained for final showcase? |
| --- | --- | --- | --- | --- |
| K-Means | Yes | Yes | No | No |
| DBSCAN | No | No | Yes | Contrast only |
| Agglomerative Clustering | Yes | Yes | No | No |
| Bisecting K-Means | Yes | Yes | No | Yes |

This table is deliberately **not** presented as a controlled benchmark. The original exploratory workflow used partly different preprocessing choices across methods, so the comparison is educational rather than apples-to-apples.

## Final Showcase Model

The final retained workflow comes from the strongest original local evidence:

- `BisectingKMeans`
- `n_clusters=10`
- `MinMaxScaler`
- features:
  - `danceability`
  - `energy`
  - `speechiness`
  - `acousticness`
  - `instrumentalness`
  - `liveness`
  - `valence`
  - `tempo`
- `init='k-means++'`
- `bisecting_strategy='largest_cluster'`
- `random_state=42`
- `n_init=10`

It was retained because it assigns every track to a cluster and provided the clearest showcase narrative for exploratory catalogue segmentation.

## Results

The key retained findings from the original local course analysis are:

- **10 clusters** in the final Bisecting K-Means workflow
- saved silhouette score of **about 0.2302**
- **complete catalogue assignment** for the retained final model
- DBSCAN noise share of **about 66.38%** in the explored setup

Interpretation matters here:

- the silhouette score indicates **modest separation**, not strong separation
- overlapping musical characteristics are expected
- internal clustering metrics do **not** measure playlist enjoyment
- the retained clusters are best treated as **exploratory catalogue segments**

## Streamlit Dashboard

The root dashboard entry point is:

```bash
streamlit run app.py
```

The app displays:

- a project overview and bootcamp framing
- the retained final model configuration
- an honest interpretation of the original silhouette score
- a compact summary of explored methods
- cluster-size and cluster-profile visualisations
- synthetic demonstration sample rows
- the DBSCAN contrast result
- visible project limitations

The dashboard consumes only **public-safe synthetic demo data and aggregate outputs**.

## Data Availability

The original dataset was provided as course material through the WBS Coding School learning management system. The original source and redistribution licence were not included in the available course documentation. For this reason, the raw dataset and full track-level outputs are not distributed in this repository. A synthetic demonstration dataset is included so that the notebook and dashboard remain reproducible.

## Repository Structure

```text
spotify-clustering-bootcamp-project/
├── README.md
├── SHOWCASE_BUILD_REPORT.md
├── LICENSE_NOTE.md
├── app.py
├── requirements.txt
├── .gitignore
├── data/
│   ├── README.md
│   └── demo_tracks.csv
├── notebooks/
│   └── spotify_clustering_showcase.ipynb
├── src/
│   ├── __init__.py
│   ├── data.py
│   ├── clustering.py
│   ├── demo_data.py
│   └── evaluation.py
├── outputs/
│   ├── cluster_profiles.csv
│   ├── demo_cluster_assignments.csv
│   └── model_summary.csv
├── assets/
│   ├── cluster_profiles.png
│   ├── cluster_sizes.png
│   └── model_comparison.png
└── docs/
    └── methodology.md
```

Superseded files from the original workspace are preserved locally in an ignored archive directory and are not part of the public GitHub contents.

## Setup

Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Generate or refresh the public demo data and outputs:

```bash
python -m src.demo_data
```

Run the notebook:

```bash
jupyter notebook notebooks/spotify_clustering_showcase.ipynb
```

Run the Streamlit dashboard:

```bash
streamlit run app.py
```

## Limitations

- The original raw dataset is not included because the source and redistribution licence were not documented.
- The dashboard and notebook use **synthetic** data for public reproducibility.
- There are no human-labelled playlist-quality targets.
- Audio-feature similarity is only a proxy for playlist suitability.
- The original retained silhouette score is modest.
- The original exploratory comparisons used partly different preprocessing choices across methods.
- There is no live Spotify API, recommendation engine, or user-outcome evaluation.
- This is a bootcamp showcase, not a production system.

## What I Learned

- Scaling strongly affects distance-based clustering behavior.
- Internal clustering metrics do not equal user value.
- Large outlier shares can reveal model mismatch rather than model failure in the abstract.
- Model interpretability matters when presenting unsupervised work.
- Data provenance and reproducibility decisions are part of good ML communication, not just implementation details.
