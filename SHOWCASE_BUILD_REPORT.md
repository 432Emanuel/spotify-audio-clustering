# Spotify Showcase Build Report

## 1. Summary

The repository was reworked from a mixed bootcamp workspace into a single public-safe showcase centered on:

- one reproducible notebook
- one root Streamlit app
- one deterministic synthetic demo-data workflow
- one documented methodology story

The final public story is:

This project explored several clustering approaches on a private bootcamp Spotify dataset. The strongest retained workflow is a ten-cluster Bisecting K-Means setup documented from the original local analysis. The public repository uses synthetic demo data and aggregate outputs so the notebook and dashboard remain reproducible without redistributing private course data.

## 2. Final Repository Tree

```text
spotify-clustering-bootcamp-project/
├── README.md
├── SHOWCASE_BUILD_REPORT.md
├── LICENSE_NOTE.md
├── app.py
├── requirements.txt
├── .gitignore
├── assets/
│   ├── cluster_profiles.png
│   ├── cluster_sizes.png
│   └── model_comparison.png
├── data/
│   ├── README.md
│   └── demo_tracks.csv
├── docs/
│   └── methodology.md
├── notebooks/
│   └── spotify_clustering_showcase.ipynb
├── outputs/
│   ├── cluster_profiles.csv
│   ├── demo_cluster_assignments.csv
│   └── model_summary.csv
└── src/
    ├── __init__.py
    ├── clustering.py
    ├── data.py
    ├── demo_data.py
    └── evaluation.py
```

Ignored local archive:

```text
archive/pre_showcase_cleanup/
```

## 3. Archived Files

Moved into the ignored local archive:

- `dashboard/`
  - previous dashboard code, result CSVs, and old visual assets
  - reason: duplicate legacy dashboard surface, contained non-public-safe track-level result files
- `notebooks/01_kmeans.ipynb`
- `notebooks/02_dbscan.ipynb`
- `notebooks/03_agglomerative_clustering.ipynb`
- `notebooks/04_bisecting_kmeans.ipynb`
  - reason: reconstructed repo notebooks were no longer the final showcase narrative

Not archived:

- `data/spotify_5000_songs.csv`
  - reason: raw course data should not remain on the public repository surface and should not be copied into the archive

## 4. Dataset Handling

Confirmed:

- the original course dataset is **not** included in the public repository surface
- provenance wording was added to `README.md`, `LICENSE_NOTE.md`, `docs/methodology.md`, and `data/README.md`
- the public demo workflow uses deterministic **synthetic** data

Public-safe demo approach:

- `src/demo_data.py` generates fictional track and artist names
- `data/demo_tracks.csv` contains synthetic records only
- `outputs/demo_cluster_assignments.csv` contains synthetic per-track assignments only
- `outputs/cluster_profiles.csv` contains aggregate cluster summaries only
- `outputs/model_summary.csv` separates original-course evidence from public demo reproducibility

## 5. Technical Workflow

### Public reproducible demo workflow

1. Generate deterministic synthetic demo data with `python -m src.demo_data`
2. Load synthetic tracks and aggregate outputs
3. Run the public notebook `notebooks/spotify_clustering_showcase.ipynb`
4. Run `streamlit run app.py` to inspect the public-facing dashboard

### Original-course result evidence

Retained only as documented evidence, not as redistributed data:

- original local dataset size: `5,235`
- final retained workflow: ten-cluster Bisecting K-Means
- retained final parameters:
  - `MinMaxScaler`
  - `k-means++`
  - `largest_cluster`
  - `random_state=42`
  - `n_init=10`
- saved original silhouette score: approximately `0.2302`
- original explored DBSCAN noise share: approximately `66.38%`

### Separation between the two

- original evidence is presented as documented findings from the private course workflow
- public demo outputs are explicitly synthetic and do not attempt to reproduce the original track-level data

## 6. Claims Preserved

Public numeric or technical claims retained in the showcase:

- `5,235` rows in the original local course dataset
  - evidence: prior audit and original local notebook evidence outside the public repo
- four explored algorithms:
  - K-Means
  - DBSCAN
  - Agglomerative Clustering
  - Bisecting K-Means
  - evidence: original local notebook set and audit
- final retained Bisecting K-Means setup:
  - `10` clusters
  - `MinMaxScaler`
  - 8 selected audio features
  - `init='k-means++'`
  - `bisecting_strategy='largest_cluster'`
  - `random_state=42`
  - `n_init=10`
  - evidence: original executed Bisecting deep-dive notebook and audit
- saved silhouette score approximately `0.2302`
  - evidence: original executed Bisecting deep-dive notebook and audit
- DBSCAN noise share approximately `66.38%`
  - evidence: original exported DBSCAN result and audit

## 7. Claims Removed Or Reworded

Removed or weakened:

- any claim that the project is already “GitHub-ready”
  - reason: repository was restructured specifically to become public-safe
- any claim of formal algorithm superiority
  - reason: original comparisons used partly different preprocessing choices
- any claim that the silhouette score is strong
  - reason: `0.2302` is better framed as modest separation
- any claim of playlist quality, customer impact, or recommendation-system performance
  - reason: there are no human labels or user-outcome evaluations
- any implication that the distributed demo rows are real Spotify tracks
  - reason: all public demo rows are synthetic by design
- any implication that the dataset provenance or redistribution rights are known
  - reason: they are not documented in the available course material

## 8. Validation Results

### Notebook execution

- Result: **passed**
- Command used:
  - `python -m jupyter nbconvert --to notebook --execute --inplace notebooks/spotify_clustering_showcase.ipynb`

### Dashboard smoke test

- Result: **passed**
- Streamlit app started successfully at `http://localhost:8501`
- HTTP probe returned `200 OK`

### Syntax checks

- Result: **passed**
- Command used:
  - `python -m compileall app.py src`

### Demo-data generator

- Result: **passed**
- Command used:
  - `python -m src.demo_data`

### Output schema checks

- Result: **passed**
- Verified public output files:
  - `data/demo_tracks.csv`
  - `outputs/demo_cluster_assignments.csv`
  - `outputs/cluster_profiles.csv`
  - `outputs/model_summary.csv`

### File and path scan

- Result: **passed**
- Raw course dataset absent from the public surface
- No public-surface hits for:
  - `/Users/`
  - `omnipotato`
  - `open.spotify.com`
  - `spotify:track`
  - `sk-...`

### Public-data scan

- Result: **passed**
- Public demo files contain fictional track and artist names only
- No original Spotify IDs or URLs remain in the public demo outputs

### Dashboard screenshot

- Result: **not available**
- The Streamlit app runs successfully at `http://localhost:8501`
- Screenshot tooling (selenium, playwright, wkhtmltoimage, webkit2png, headless Chrome) was unavailable in this environment
- Note: A screenshot can be added manually after the repository is pushed

## 9. Final Publication Polish (2026-07-15)

### README wording update

- Changed: "publication-ready bootcamp showcase" → "curated bootcamp showcase"
- Reason: More accurate framing of the repository purpose

### Repository structure correction

- Added: `SHOWCASE_BUILD_REPORT.md` to the repository tree
- Removed: `archive/` directory from the public tree (it is `.gitignore`-ed and preserved locally only)
- Added note explaining that superseded files are in an ignored local archive

### Trailing whitespace fix

- Fixed trailing whitespace in README.md workflow section (lines 44-48)

### Validation re-run

All technical checks re-validated successfully:

- Python syntax: **passed** (`python -m compileall app.py src/`)
- Demo data generator: **passed** (`python -m src.demo_data`)
- Notebook execution: **passed** (`jupyter nbconvert --execute`)
- No problematic absolute/relative paths: **passed**
- All README-linked images present: **passed**
- Git diff whitespace check: **passed** (after fix)

### Public-surface verification re-scan

- No original dataset file present
- No real Spotify IDs or URLs
- No absolute paths beginning with `/Users/omnipotato`
- No secrets, credentials, or `.env` content
- No personal emails or usernames

### Demo-data labelling verification

- `data/demo_tracks.csv` is clearly synthetic:
  - `source_label` column: "synthetic demonstration record"
  - `is_synthetic` column: `True`
  - Fictional track names (e.g., "Aurora Sketch 01-01")
  - Fictional artist names (e.g., "Northbound")
- Dashboard and charts explicitly labeled "Synthetic Demo"
- Demo generation code uses clearly fictional word arrays

### Documentation consistency cross-check

Verified consistency across all documentation:

- Dataset origin: WBS Coding School LMS (all docs agree)
- Unknown redistribution licence: acknowledged (all docs agree)
- Original dataset exclusion: consistent (all docs agree)
- Synthetic demo data: clearly distinguished (all docs agree)
- Original evidence vs public reproducibility: consistent (all docs agree)
- Final Bisecting K-Means configuration: 10 clusters, MinMaxScaler, 8 features (all docs agree)
- Silhouette score ~0.2302: consistent (all docs agree)
- DBSCAN noise share ~66.38%: consistent (all docs agree)

## 10. Remaining Manual Tasks

- Add a dashboard screenshot if you want a visual preview asset in the repository
- Visually inspect the executed notebook in Jupyter one last time
- Visually inspect the README on GitHub after pushing
- Confirm the final GitHub repository name is `spotify-playlist-clustering`
- Decide on the repository licence for the code itself
- Review the ignored local archive before committing, if you want to keep or remove it locally

## 10. Git Status

### Status at initial build completion

- modified:
  - `.gitignore`
  - `README.md`
  - `requirements.txt`
- deleted from public surface:
  - legacy `dashboard/` files
  - `data/spotify_5000_songs.csv`
  - legacy notebooks `01` to `04`
- added:
  - `LICENSE_NOTE.md`
  - `SHOWCASE_BUILD_REPORT.md`
  - `app.py`
  - `assets/`
  - `data/README.md`
  - `data/demo_tracks.csv`
  - `docs/`
  - `notebooks/spotify_clustering_showcase.ipynb`
  - `outputs/`
  - `src/`

### Status after final publication polish (2026-07-15)

Additional changes:
- README.md: minor wording and structure corrections (trimmed trailing whitespace)

Final `git status --short`:

```
M .gitignore
M README.md
D dashboard/README.md
D dashboard/app.py
D dashboard/data/bisecting_kmeans_final_playlists.csv
D dashboard/data/dbscan_results.csv
D dashboard/data/hierarchical_results_clean.csv
D dashboard/data/kmeans_results.csv
D dashboard/feature_correlation_matrix.png
D dashboard/feature_diagram.jpg
D dashboard/feature_distributions.png
D dashboard/feature_importance.png
D dashboard/feature_importance_analysis.png
D dashboard/helpers.py
D dashboard/requirements.txt
D data/spotify_5000_songs.csv
D notebooks/01_kmeans.ipynb
D notebooks/02_dbscan.ipynb
D notebooks/03_agglomerative_clustering.ipynb
D notebooks/04_bisecting_kmeans.ipynb
M requirements.txt
?? LICENSE_NOTE.md
?? SHOWCASE_BUILD_REPORT.md
?? app.py
?? assets/
?? data/README.md
?? data/demo_tracks.csv
?? docs/
?? notebooks/spotify_clustering_showcase.ipynb
?? outputs/
?? src/
```

No commit or push was performed.
