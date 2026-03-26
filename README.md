# Spotify Clustering Bootcamp Project

This repository is a cleaned, GitHub-ready version of my Spotify clustering work.
It was created as part of my **Data Science Bootcamp** project work.

The repository contains four streamlined notebooks (one per clustering method) plus an integrated dashboard for presenting and comparing results.

## Included Clustering Methods

- KMeans
- DBSCAN
- Agglomerative Clustering
- Bisecting KMeans

## Repository Structure

```text
spotify-clustering-bootcamp-project/
├── notebooks/
│   ├── 01_kmeans.ipynb
│   ├── 02_dbscan.ipynb
│   ├── 03_agglomerative_clustering.ipynb
│   └── 04_bisecting_kmeans.ipynb
├── data/
│   └── spotify_5000_songs.csv
├── dashboard/
│   ├── app.py
│   ├── helpers.py
│   ├── requirements.txt
│   ├── data/
│   │   ├── kmeans_results.csv
│   │   ├── dbscan_results.csv
│   │   ├── hierarchical_results_clean.csv
│   │   └── bisecting_kmeans_final_playlists.csv
│   └── ... (dashboard assets)
├── figures/
├── requirements.txt
└── .gitignore
```

## Running the Notebooks

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Start Jupyter:

```bash
jupyter notebook
```

3. Open and run the notebooks in `notebooks/`.

Path note: notebooks use relative paths (`../data/...`, `../figures/...`) to stay repository-friendly.

## Running the Dashboard

From the repository root:

```bash
pip install -r dashboard/requirements.txt
streamlit run dashboard/app.py
```

Then open: `http://localhost:8501`

The dashboard reads result files from `dashboard/data/` by default.
