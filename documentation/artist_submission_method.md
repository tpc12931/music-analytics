# Artist versus Song: revised final-model method and numerical findings

**Rebuilt and numerically tested December 7, 2026.** Study type: descriptive/retrospective, ordinary least squares on the same fitted rows. No training/test split as instructed for BUAN 314.

## Decision problem

Does prior Billboard-derived *artist* chart history explain later Spotify popularity beyond the song's own audio characteristics and public metadata? A music-discovery editor can use the answer to inform a **human review shortlist**, not to automate music investments or claim release-day viral forecasts.

The numeric target is the later-collected Spotify popularity snapshot (0–100). The binary target is **the same popularity score at least 20** (0/1). That is roughly the most popular 11.2% of the chronology-screened sample, based on the publisher snapshot, **not Billboard membership**. This derived target is exploratory and not independent of the numeric target. It should be checked by the instructor if the course expects two conceptually distinct outcomes.

The earlier Billboard hit/non-hit label remains available for descriptive and sampling sensitivity tests, not the *official revised* yes/no model. Its full unsampled correlation with the historical-artist predictor is only **0.112**, which fails the professor's approximate `abs(r) >= 0.20` screen. We do not conceal this result or use the original artificial 5:1 hit prevalence in the new main models.

## Data provenance and analytic population

- Publisher: **MusicOSet v2** (Silva, Mota, Moro), https://doi.org/10.5281/zenodo.4904639, published October 2019.
- Official checksum-verified archives: `additional.zip` (MD5 `88626a90c7f4bdf0cfdb6c39a2c2fd31`) and `musicoset_popularity.zip` (MD5 `f14c16252f1cb3af49f5f8fad56deaaa`). The current package uses a download script. See [provenance](data_provenance.md) for the CC BY 4.0 attribution.
- Expanded source: **911,027** songs, comprising **11,959 labeled historical Hot 100 hits** and **899,068 non-hit songs** by artists who have charted. The source is not all music ever released.
- **7,653** labeled hit tracks have a first observed chart week **on or before** their *stored* release date, possibly due to reissues or later album releases; source release dates are not necessarily original first-release times.
- Focus on recorded song release dates January 1, 2010–December 29, 2018, excluding hit records that had already charted on/before stored release, plus incomplete source values.
- Row accounting: **596,390** date/chronology-eligible records, minus **3,606** with required input or first-artist-ID missing, equals **592,784 final songs**, including **1,638 labeled Billboard hits**.
- The above selection excludes hits nonrandomly and cannot be generalized as unbiased music-industry prevalence.

## Predictor timing and models

Five originally used acoustic/metadata inputs: instrumentalness (0–1), loudness (dB), energy (0–1), explicit flag (0/1), and collaboration flag (0/1). Artist history comes exclusively from weekly `artist_chart.csv` dated **at least 28 days before the stored release date**: `artist_log_weeks_3y = ln(1 + distinct chart weeks in preceding 1095 days)` and `artist_chart_active_1y` (whether any weekly artist record occurs during the preceding year). First credited Spotify artist ID is a practical proxy for primary artist, not validated artist role. **Later artist Spotify follower/popularity snapshots are not used.**

Final **numeric** model: ordinary least squares for 0–100 popularity score. Final **binary** model: ordinary least squares linear probability model for score ≥20 at 0.5 classification cutoff. Both use the **same 592,784 complete rows and same seven predictors**. The audio and metadata variants are supplemental nested-model descriptive comparisons; their in-sample R² cannot exceed that of the combined model, by construction. No logistic regression or train/test procedure is claimed.

## Results from raw-source reanalysis

| Metric | Audio and metadata OLS | Audio + artist-history OLS |
|---|---:|---:|
| Numeric popularity R² (in sample) | 0.1450 | **0.2936** |
| Numeric RMSE (Spotify points) | 10.9043 | **9.9114** |
| Binary popularity ≥20 R² | 0.1005 | **0.2171** |
| Binary accuracy at cutoff 0.5 | 88.793% | **89.902%** |
| Majority-class accuracy | 88.799% | **88.799%** |
| Binary true positives | 352 | **13,173** |
| Binary false positives | 385 | **6,631** |
| Binary recall | 0.53% | **19.84%** |
| Fitted binary scores outside [0,1] | 9.94% | **14.90%** |

Combined binary confusion: TN **519,754**, FP **6,631**, FN **53,226**, TP **13,173**; correctly classified share is 89.902%. There are **88,322 negative** linear probability scores and zero above one (these are left unmodified). Population prevalence of popularity≥20 is **66,399 / 592,784 = 11.201%**.

Pearson r of three-year log artist-chart history with numeric popularity **+0.4514**, with popularity≥20 **+0.3939**, and with original Billboard label **+0.1121**. Two revised Spotify targets meet the rubric's ~0.20 effect-size screen without reweighting source-label prevalence. The rough 5% significance heuristic `2/sqrt(592784)` is approximately **0.0026**, which does *not* replace the course effect-size criterion.

## Threshold-selection sensitivity

The **20**-score cutoff was chosen after exploratory screening; it is not externally defined or pre-registered. In this screened cohort, moving the cutoff from **20** to **25, 30, 35, 40, 45, or 50** keeps prior artist-history correlation at or above **0.217**, but class prevalence drops from 11.2% to 1.5%, and the mandatory 0.5 cutoff ceases to identify positives at higher thresholds. Inspect `outputs/tables/artist_submission_results.json` for complete prevalence, Pearson r, R², TP and FP by threshold. Do not cherry-pick a cutoff without documenting these tradeoffs.

## Same-artist sensitivity and interpretive limit

The earlier 2026-11-30 pilot (retained in `artist_vs_song_pilot.md`) compared historical Billboard hit/nonhit success across artists and within matched artists. Prior artist chart history explained more variation *across artists*, but within same-artist matching the hit-label R² hardly changed (0.0467 to 0.0469) and recall was still zero. That sensitivity test operates on a differently selected 5:1 sample, so its figures are *not* numerically comparable to the new unsampled Spotify models. Together the analyses support a conservative conclusion: artist history may describe visibility differences, not reliably tell which track by the same artist will break out.

## Decision-use boundaries

Do not claim causal effects, independent validation, Spotify launch-day predictions, calibrated new-song probabilities, or a general public music-market sample. Real use would require verified first-release dates, contemporaneous promotional exposure, playlist inclusion, first-week listener counts, a time-forward validation sample, and a stable target definition. The proposed review-queue optimization is **not implemented** for this class project.

## Exact reproducibility

`bash run_all.sh` (with Python, Node, LaTeX, and LibreOffice installed) obtains and verifies exact publisher source ZIPs; runs `scripts/10_artist_submission.py`, `11_build_artist_report.py`, `12_build_artist_html.py`, the PptxGenJS slide generator, and Overleaf packaging. The code and exact package versions are in README. The work is replicable without publishing original publisher files.
