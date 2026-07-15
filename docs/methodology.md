# Methodology

## Purpose

This project is presented as a bootcamp showcase rather than a production recommendation system or a controlled scientific benchmark.

The public repository focuses on a technically honest story:

- several clustering approaches were explored on a private course dataset
- the strongest retained workflow is a ten-cluster Bisecting K-Means analysis
- the public notebook and dashboard use synthetic data for reproducibility
- original local-course evidence is preserved only as documented findings, not as redistributed raw data

## Original Workflow Evidence

The strongest original evidence was found in the local bootcamp workspace outside the public showcase repository:

- `11_UML/Notebooks/bisecting_kmeans_deep_dive.ipynb`
- `11_UML/Notebooks/5_DBSCAN_spotify.ipynb`
- `11_UML/Notebooks/6_AgglomerativeClustering_spotify.ipynb`
- `11_UML/SPOTIFY_PROJECT_AUDIT.md`

Confirmed evidence retained in the public documentation:

- original local course dataset size: `5,235` rows
- explored methods:
  - K-Means
  - DBSCAN
  - Agglomerative Clustering
  - Bisecting K-Means
- final retained Bisecting K-Means setup:
  - `10` clusters
  - `MinMaxScaler`
  - `danceability`, `energy`, `speechiness`, `acousticness`, `instrumentalness`, `liveness`, `valence`, `tempo`
  - `init='k-means++'`
  - `bisecting_strategy='largest_cluster'`
  - `random_state=42`
  - `n_init=10`
- saved original silhouette score: approximately `0.2302`
- original explored DBSCAN noise share: approximately `66.38%`

## Data Provenance And Public Restrictions

The original dataset was provided through the WBS Coding School learning management system. The original source, acquisition method, and redistribution licence were not documented in the available course materials.

That leads to two public-facing decisions:

1. The original raw dataset is excluded from this repository.
2. The full original track-level clustering exports are excluded from this repository.

Instead, the repository includes a deterministic synthetic dataset for reproducible demonstration.

## Feature Definitions

The final showcase workflow uses eight audio-feature columns from the original local-course analysis:

- `danceability`
- `energy`
- `speechiness`
- `acousticness`
- `instrumentalness`
- `liveness`
- `valence`
- `tempo`

These were retained because they are continuous, interpretable, and suitable for exploratory similarity-based clustering.

## Preprocessing

The original workflow evidence supports the following preprocessing steps:

- whitespace cleanup for column names
- separation of metadata from modelling features
- missing-value checks and defensive handling
- Min-Max scaling for the retained final workflow

The audit also confirmed that the original dataset contained duplicate IDs and duplicate track/artist combinations. The public showcase does not silently deduplicate records, because no single justified deduplication rule was documented in the original workflow.

## Algorithm Characteristics

### K-Means

- assigns every row to a cluster
- requires a predefined cluster count
- straightforward to interpret
- sensitive to feature scaling and the chosen feature space

### DBSCAN

- does not require a predefined cluster count
- can label points as noise
- useful when dense local structure is expected
- under the explored setup here, it left a large share of the catalogue as noise

### Agglomerative Clustering

- assigns every row to a cluster
- requires a cluster-count decision for flat cluster extraction
- useful for hierarchical structure
- sensitive to linkage choice and scaling

### Bisecting K-Means

- assigns every row to a cluster
- requires a predefined cluster count
- offers a hierarchical splitting process while staying close to centroid-based clustering
- was retained as the final showcase workflow

## Why The Public Comparison Is Framed Carefully

The original local notebooks did not constitute a fully controlled apples-to-apples benchmark across all algorithms.

The audit found differences in:

- selected feature sets
- scaling choices
- preprocessing decisions by method

For that reason, the public repository uses a learning-oriented comparison table rather than a formal leaderboard.

## Final Retained Workflow

The final retained workflow is the original local-course Bisecting K-Means configuration:

- `MinMaxScaler`
- `10` clusters
- `k-means++` initialisation
- `largest_cluster` bisection strategy
- `random_state=42`
- `n_init=10`

The original saved silhouette score of approximately `0.2302` is presented honestly as a modest clustering result. It indicates some structure, but it does not imply strong separation, playlist quality, or user satisfaction.

## DBSCAN Contrast Result

In the explored DBSCAN setup retained as evidence, approximately `66.38%` of rows were labelled as noise.

This is not presented as proof that DBSCAN is inherently bad. Instead, it is presented as a useful learning result:

- density-based clustering was not suitable for complete catalogue segmentation under the tested setup
- a model that assigns every track became preferable for the stated exploratory objective

## Separation Between Original Evidence And Public Demo

### Original evidence

- private local course dataset
- saved notebook outputs in the older workspace
- documented metrics and parameter choices

### Public demo

- synthetic `demo_tracks.csv`
- deterministic `src/demo_data.py`
- public-safe aggregate outputs
- public-safe Streamlit dashboard

The demo data are not intended to reproduce the original score or the original catalogue exactly. Their purpose is reproducibility and safe presentation.
