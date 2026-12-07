# Data dictionary — revised Artist vs Song study

Unit: **one song/Spotify track**. Publisher: MusicOSet expanded archive + historical `artist_chart.csv` / `song_chart.csv`. Numeric dashes are missing, not zero. Main final cohort 592,784 songs, 2010–2018 and chronology-screened. Model predictors are only available-at-release-plausible song attributes and dated prior artist-chart records; Spotify popularity is later measured outcome.

| Column | Type | Meaning | Used |
|---|---|---|---|
| `song_id` | Identifier | Source Spotify track ID, unique | Join and dedupe |
| `song_name` | Text | Publisher track name | ID only, not published |
| `id_artists` | List text | Source credited Spotify artist IDs | Primary artist parsed |
| `name_artists` | Text | Source credited artist names | Not modeled |
| `popularity` | Numeric 0–100 | Later collection-time Spotify popularity snapshot; not release-day | **Numeric outcome** |
| `explicit` | Binary metadata | Explicit track designation | Encoded predictor |
| `song_type` | Categorical | Solo / Collaboration per source | Encoded predictor |
| `track_number` | Integer | Source album sequencing | Not modeled |
| `num_artists` | Count | Number of credited artists | Not modeled |
| `num_available_markets` | Count | Spotify market availability at collection time; potential leakage | Excluded |
| `release_date` | Date | Source date, can represent reissue / later release | Timing screen |
| `duration_ms` | Numeric milliseconds | Track duration | Not modeled |
| `key` | Category | Encoded musical key | Not modeled |
| `mode` | Binary musical mode | Encoded major/minor category | Not modeled |
| `time_signature` | Category/count | Beat count or source meter code | Not modeled |
| `acousticness` | Numeric 0–1 | Estimated acousticness | EDA candidate only |
| `danceability` | Numeric 0–1 | Estimated danceability | EDA candidate only |
| `energy` | Numeric 0–1 | Estimated intensity/energy | Predictor |
| `instrumentalness` | Numeric 0–1 | Estimated absence of vocal content | Predictor |
| `liveness` | Numeric 0–1 | Estimated live-performance character | Not modeled |
| `loudness` | Numeric dB | Estimated track loudness | Predictor |
| `speechiness` | Numeric 0–1 | Estimated spoken-word proportion | Not modeled |
| `valence` | Numeric 0–1 | Estimated musical positivity | EDA candidate only |
| `tempo` | Numeric beats/minute | Estimated tempo | Not modeled |
| `hit` | Binary derived | 1 if in source `hits_dataset.csv`, 0 if source nonhit | Descriptive diagnostic only |
| `primary_artist_id` | ID derived | First 22-character quoted Spotify artist ID in `id_artists` | Artist history join |
| `first_chart_week` | Date derived | First `song_chart.csv` week by song ID | Chronology screen only |
| `explicit_01` | Binary derived | 1 if original explicit flag true | Predictor |
| `collab_01` | Binary derived | 1 if song type collaboration | Predictor |
| `artist_weeks_prior_3y` | Integer derived | Distinct weekly `artist_chart` dates 1095 days before 28-day pre-release buffer | Derived feature |
| `artist_log_weeks_3y` | Numeric derived | `ln(1 + artist_weeks_prior_3y)` | **Predictor** |
| `artist_weeks_prior_1y` | Integer derived | Distinct weekly `artist_chart` dates 365 days before buffer | Derived feature |
| `artist_chart_active_1y` | Binary derived | At least one weekly artist chart date in preceding 1y (buffered) | **Predictor** |
| `popular20` | Binary derived | 1 if *later* Spotify popularity >=20, 0 otherwise | **Binary outcome**, exploratory |
| `history_bucket` | Category derived | 0, 1–12, 13–52, 53–104, 105+ prior 3-year chart weeks | EDA display only |

Publisher's weekly `artist_chart.csv` is not a Spotify artist-followers table: `artist_id` is join key, `week` is dated weekly record; `rank_score`, `peak_position`, `weeks_on_chart` are available but not included in lookback to avoid cumulative/unknown-state interpretation. Source `song_chart.csv` first week is only used to identify problematic source release dates.
