# Wrangling decision log — revised Artist vs Song cohort

| Step | Input rows | Output rows | Justification |
|---|---:|---:|---|
| Read unchanged `hits_dataset.csv` | 11,959 | 11,959 | Publisher's historically labeled Hot 100 hits |
| Read unchanged `nonhits_dataset.csv` | 899,068 | 899,068 | Nonhits by artists from publisher's chart-associated artist pool |
| Combine without resampling | 911,027 | 911,027 | Keep original source prevalence, do not use previously approved 5:1 case-control sample in new main model |
| Parse numerical dashes as NA, identify primary artist ID, and parse dates | 911,027 | 911,027 | Do not invent zeros, use first credited Spotify artist ID as an approximation |
| Restrict recorded release dates to 2010-01-01 through 2018-12-29 | 911,027 | 599,920 | Limit to defined study period |
| Require charting songs to first chart after release | 599,920 | 596,390 | Remove 3,530 chronology conflicts in the window. The full-source count of 7,653 includes dates outside the window. |
| Remove rows incomplete in popularity or one of 7 model predictors, or without a primary artist ID | 596,390 | **592,784** | Two OLS models must use identical clean rows; 3,606 rows excluded |
| Define 3y log chart history, 1y chart flag | 592,784 | 592,784 | Read only weekly artist records at least 28 days before recorded release; no later Spotify artist metrics |
| Define thresholded binary target `popular20` | 592,784 | 592,784 | 66,399 songs have later Spotify score >=20 (11.201%); threshold chosen after initial exploration |
| Fit two required OLS models and five-term audio and metadata comparison | 592,784 | 592,784 | Both official models same population and predictor set; no holdout per course instructions |
| Export 15-column analysis-ready processed file; validate uniqueness, codebook ranges, source correlations and complete row accounting | 592,784 | 592,784 | `scripts/10_artist_submission.py` writes `data/processed/song_model_2010_2018.csv.gz`; `scripts/16_validate_processed.py` tests the result. Local tested size ≈17.4 MB, intentionally excluded from GitHub pending raw-data redistribution rights. |

**Primary analyses:** `scripts/10_artist_submission.py`, `outputs/tables/artist_submission_results.json`, `outputs/tables/artist_visual_data.json`. No original publisher ZIPs are modified. Charts 11–18 represent full data except Figure 12's fixed-seed display sample of 2,200 records.

**Original project legacy:** Older 5:1 reports and scripts remain in version history for sensitivity and process audit. Their 71,411 modeling rows, 83.25% accuracy and zero predicted Billboard hits do not describe the revised primary cohort and must never be mixed into the new final report.
