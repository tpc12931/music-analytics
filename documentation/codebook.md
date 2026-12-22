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


## Analysis-ready processed file: exact audited 15-column codebook (Part 5)

The current master script now creates `data/processed/song_model_2010_2018.csv.gz` from the unchanged publisher ZIPs. The **592,784-song** file was generated and inspected locally on December 21, 2026; it is **not committed to public GitHub** because it contains publisher-derived row-level content. A fresh clone regenerates it with `bash run_all.sh`, and `scripts/16_validate_processed.py` checks its counts, types, missingness, uniqueness, ranges, source correlations and row accounting. Every value below reflects the **processed complete-case cohort**, not the full raw MusicOSet archive. Missingness is 0% by construction after justified complete-case filtering, not a claim that the publisher source had no missing values.

| Name | Label | Type | Units | Observed range / categories | Missing in processed | Raw source | Transformation | Notes |
|---|---|---|---|---|---|---|---|---|
| song_id | Unique song ID | Identifier | Spotify ID | 592,784 unique | 0% | Song source `song_id` | Retained, uniqueness checked | An anonymized provider ID, not a user ID |
| primary_artist_id | Primary credited artist | Identifier | Spotify ID | 9,360 distinct | 0% | Source `id_artists` | Extract first 22-character artist ID | Can underrepresent secondary collaborators |
| release_date | Stored song release date | Date | ISO calendar date | 2010-01-01 – 2018-12-29 | 0% | Source `release_date` | Parse to datetime; chronology screen | May represent album/reissue release, not first release |
| popularity | Later Spotify popularity | Integer | Spotify points (0–100) | 0–88 observed | 0% | Source `popularity` | Parse numeric; remove missing | Numeric outcome, collection-time snapshot |
| popular20 | Popularity at least 20 | Binary | 0/1 | 0 or 1 | 0% | Derived from `popularity` | Indicator of score≥20 | Exploratory post-hoc second outcome |
| hit | Historical Billboard membership | Binary | 0/1 | 0 or 1 | 0% | Expanded MusicOSet source file label | 1 for publisher hit archive, 0 for nonhit | Descriptive diagnostic, not main yes/no outcome |
| instrumentalness | Acoustic instrumentalness | Numeric | 0–1 score | 0–1 | 0% | Source `instrumentalness` | Parse numeric, keep complete cases | Predictor |
| loudness | Track loudness | Numeric | dB | -60.0 to +1.503 dB | 0% | Source `loudness` | Parse numeric, keep complete cases | Predictor |
| energy | Acoustic energy | Numeric | 0–1 score | 0–1 | 0% | Source `energy` | Parse numeric, keep complete cases | Predictor |
| explicit_01 | Explicit track flag | Binary | 0/1 | 0 or 1 | 0% | Source `explicit` | Map true/false to 1/0 | Predictor |
| collab_01 | Collaboration track flag | Binary | 0/1 | 0 or 1 | 0% | Source `song_type` | Map Collaboration to 1, other to 0 | Predictor; first credited artist approximates lead artist |
| artist_log_weeks_3y | Log prior 3-year chart weeks | Numeric | ln(1 + weeks) | 0–5.068904 | 0% | Derived from dated `artist_chart.csv` | Natural log of one plus the 3-year count | Predictor; 28-day pre-release buffer |
| artist_chart_active_1y | Any prior-year artist chart activity | Binary | 0/1 | 0 or 1 | 0% | Derived from dated `artist_chart.csv` | 1 if prior-year count >0 | Predictor; 28-day pre-release buffer |
| artist_weeks_prior_3y | Prior 3-year artist chart-week count | Integer | Weeks | 0–158 | 0% | Dated `artist_chart.csv` | Count distinct weeks in buffered 1095-day window | Underlying value for log predictor |
| artist_weeks_prior_1y | Prior 1-year artist chart-week count | Integer | Weeks | 0–54 | 0% | Dated `artist_chart.csv` | Count weeks in buffered 365-day window | Underlying value for activity flag |

**Validation evidence:** exactly **15 columns**, **592,784 unique song IDs**, **9,360 distinct primary artist IDs**, **0 missing required cells**, **66,399** yes outcomes, **1,638** historical chart hits; all numeric ranges and category assignments passed. The computed artist-history correlations agree with `outputs/tables/artist_submission_results.json`. No direct student sign-off on every historical cleaning step is claimed.
