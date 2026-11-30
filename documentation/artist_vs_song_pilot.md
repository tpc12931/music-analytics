# Research direction: Does the artist matter more than the song?

**Student selected this direction on November 30, 2026. Pilot analyzed and coded; this is not yet the revised final course report.**

## Three linked business questions

- **Descriptive:** How do a musician's *already observable* chart history and a song's intrinsic acoustic traits differ in their associations with historical Billboard Hot 100 appearance and later Spotify popularity?
- **Predictive, numeric (OLS):** How much of later Spotify popularity (0–100) can artist history and release-time song attributes explain together?
- **Predictive, binary (OLS linear probability model):** How much of the historical Hot 100 appearance indicator can the same legitimate pre-outcome variables explain? Evaluate at the course's 0.5 cutoff and against the majority baseline.
- **Prescriptive (proposal only):** Could an editorial team prioritize songs for human review using artist context and song traits, subject to a fixed capacity and diversity requirements? The evidence is not suitable for automatic selection or investing.

## Avoiding look-ahead bias

The source contains **artist ID, recorded song release date, weekly artist chart data, and original song chart dates**. We use the first credited Spotify artist ID as an operational approximation of primary artist. Historical artist features are the log of Billboard-derived artist chart weeks in the previous three years and whether the artist appeared during the previous one year, **ending 28 days before the recorded release date**. The publisher's artist popularity and follower counts are **2019 snapshots** and are NOT used as pre-release predictors. The artist chart combines prior song and album ranking information (MusicOSet paper, Silva et al. 2019).

Important discovery: among 11,957 hits with a matching original song-chart date, **7,653 had first observed chart appearance on/before the dataset's recorded release date**. These dates can represent later album or catalog reissues and make a naïve release-date-as-of feature leaky. Therefore the pilot restricts the release period to **2010-01-01 through 2018-12-29** and removes hits with first chart date on/before recorded release. This is a selected analytic cohort, not a full population estimate.

All figures are retrospective and **in sample** as required for BUAN 314. No holdout or logistic regression is claimed. Multiple feature sets here are exploratory sensitivity checks, **not** multiple official models selected by forecasting accuracy. The main assignment should still use one numeric OLS and one binary OLS as the professor instructs.

## Actual pilot results (reproducible from the original ZIPs)

| Setting | N (hits) | Historical hit correlation with prior artist chart weeks | Audio-only hit OLS R² | Audio + artist hit OLS R² | Audio-only hit recall at 0.5 | Combined hit recall at 0.5 |
|---|---:|---:|---:|---:|---:|---:|
| All chronologically eligible source songs, no resampling | 592,784 (1,638) | +0.112 | 0.0059 | 0.0165 | 0% | 0% |
| 5 non-hits per hit, matched within release year | 9,828 (1,638) | +0.559 | 0.201 | **0.383** | 25.6% | **60.2%** |
| 5 non-hits per hit, matched to the same primary artist | 7,560 (1,260) | approximately −0.021 | 0.0467 | **0.0469** | 0% | **0%** |

For the **release-year matched 5:1 comparison**, the 0.5-cutoff **accuracy** is 84.93% audio-only versus **89.81% combined** and the always-non-hit baseline is **83.33%**. The same-artist comparison includes a smaller subset of artists that had at least five distinct non-hit tracks per hit, and both model variants match the baseline.

In the completely **unsampled** valid cohort, the artist-history Pearson correlation with hit is approximately **+0.112**, which is statistically nonzero for the large N but **does not reach the instructor's approximately |r|≥0.20 viability screen**. The rebalanced results do reach the correlation screen only after changing case prevalence. This is still an instructor approval issue.

## Numerical Spotify popularity model in the unsampled eligible cohort

Using the same 592,784 chronologically eligible song rows (no 5:1 resampling), the **audio-only** ordinary least squares model has in-sample **R²≈0.145**. Adding the two pre-release artist-chart features increases in-sample **R²≈0.294**. This is the clearest improvement that does **not** depend on artificially changing the hit/non-hit proportion. It remains retrospective because the Spotify outcome is the later collection-time snapshot.

For the Billboard hit indicator on this same unsampled population, both versions classify **zero hits** at the required 0.5 cutoff; the class prevalence is only 0.276%. The unsampled correlation of prior artist-chart activity with historical hit status is **+0.112**, well below the professor's 0.20 threshold.

## Substantive conclusion

Artist visibility appears more informative for **comparing different artists** than an audio-only model, but when success and comparison songs are from the **same artist**, that improvement disappears. That makes the distinction between *artist reputation* and *song-level hit selection* important. The study cannot determine causality, calibrate real-world hit probabilities, or demonstrate forecasting for new releases because of the publisher's unusual historical sample and release-date limitations.

## Reproduction

Run `python scripts/09_artist_history_pilot.py` after downloading publisher MusicOSet `additional.zip` and `musicoset_popularity.zip` to `data/raw/`. The script generates:

- `outputs/tables/artist_history_pilot_results.json`
- `outputs/figures/09_artist_vs_song_hit_r2.png`
- `outputs/figures/10_artist_history_matching_sensitivity.png`

Input file MD5s are recorded in `documentation/data_provenance.md`. Source ZIPs are excluded from GitHub. Matching uses seed 314, never the later artist Spotify popularity snapshot.

## Approval checkpoint

The student has chosen the research direction. Before replacing the approved report with this alternative, confirm with the professor that (a) the selected 2010–2018 chronology-safe cohort, and (b) 5:1 case-control sampling are acceptable as the way to meet the original binary correlation threshold. Otherwise retain the result as a transparent exploratory analysis and consider revising the binary outcome or dataset.

**Sources:** MusicOSet original dataset and article: https://doi.org/10.5281/zenodo.4904639 ; https://marianaossilva.github.io/DSW2019/updates.html ; https://marianaossilva.github.io/DSW2019/assets/data/paper.pdf .
