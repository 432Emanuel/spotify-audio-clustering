# Data Availability

The original dataset used in the course analysis is **not** distributed in this repository.

It was provided as course material through the WBS Coding School learning management system. The original source, acquisition method, and redistribution licence were not documented in the available course materials.

For that reason:

- the raw course dataset is excluded from the public repository
- full track-level exports from the original analysis are not redistributed
- this repository includes a **synthetic** demonstration dataset instead

## Included file

- `demo_tracks.csv`: synthetic demonstration records with fictional track and artist names and the same eight feature columns used in the final showcase workflow

## Adding a compatible local dataset

If you want to reproduce the original private workflow locally, prepare a CSV with at least:

- `name`
- `artist`
- `danceability`
- `energy`
- `speechiness`
- `acousticness`
- `instrumentalness`
- `liveness`
- `valence`
- `tempo`

Keep that file in a private ignored location such as `data/private/`.
