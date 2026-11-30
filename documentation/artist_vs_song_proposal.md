# BUAN 314 — Proposed revised problem statements (Artist vs. Song)

**Topic selected by student on November 30, 2026.** This is a research framing draft for student review, not proof of instructor approval or a replacement for the submitted report.

## Central research question

**Does an artist's established chart history explain a song's later popularity more strongly than the song's measurable musical characteristics?**

The distinction is between information a music-discovery team could have had **before release** and an outcome measured **afterward**. The project is retrospective, not a validated live forecasting system.

### Descriptive problem statement

A music-platform discovery editor needs to understand how historically successful artists differ from less-established artists in the later Spotify popularity and Billboard Hot 100 appearance of their recorded songs. The unit is one song, the primary population is the MusicOSet expanded catalog, and the intended comparison is between intrinsic acoustic traits (instrumentalness, energy, loudness, explicit label, collaboration status) and artist-level *prior* chart appearances. The purpose is to distinguish artist recognition from song attributes when deciding what information merits investigation.

### Predictive problem statement: two required OLS outcomes

1. **Numeric outcome:** Explain a song's later 0–100 Spotify popularity score using a single OLS regression containing both artist-history and audio/metadata predictors. Judge R² and RMSE in-sample on the completed analysis rows. The score is a later snapshot, not a release-week label.
2. **Binary outcome:** Explain whether the publisher historically labeled a song as a Billboard Hot 100 hit (1) or non-hit (0) using a linear-probability OLS model with the same predictors, on the same processed sample. Report R², 0.5 confusion matrix, accuracy vs majority baseline, and fitted values outside [0,1].

Historical artist predictors are computed from original MusicOSet `artist_chart.csv` dated activity (weekly Billboard-derived artist summaries). To avoid including chart activity produced by the song itself, features stop at least **28 days before the recorded song release date**. Never use the publisher's 2019 artist-popularity or followers snapshot to predict a song released earlier.

### Prescriptive problem statement (no optimization implemented)

A discovery editorial lead could allocate a fixed number of weekly review slots to new releases, balancing the evidence from artist history, audible song characteristics, and diversity/discovery objectives. The decision is which candidates to inspect personally, not which songs to trade on or automatically promote. The objective is useful human review under editorial capacity and representation constraints. Implementing a policy requires genuine prospective evaluation that this archive cannot provide.

## Audit-based restrictions and caveats

- **Full corpus vs cleaned cohort:** Among 11,957 chart-labeled hits with an original chart date, 7,653 first appeared on the chart on/before their source release date. Using recorded `release_date` blindly would cause temporal leakage. Therefore a chronology-safe *pilot* studies releases 2010–2018 and excludes source hit tracks with first chart date on/before source release date.
- **Sample prevalence:** 592,784 eligible songs contain only 1,638 hits (0.276%). In this cohort, pre-release artist activity correlates with hit status at only +0.112, **below the instructor's approximate 0.20 viability requirement**. A separately disclosed year-matched 5:1 analytical sample yields 9,828 songs (16.67% hits); it cannot be called a natural hit prevalence or a calibrated real-world success probability.
- **Comparisons:** The pilot's audio-only and artist-only variants document baseline/sensitivity; they are not alternative algorithms or a train/test selection procedure. The official assignment can retain exactly two required combined OLS models once the dataset design is approved.
- **Result:** On the selected year-matched 5:1 pilot, R² for the hit label rises from 0.201 for audio alone to 0.383 with artist history; 0.5-threshold recall rises from 25.6% to 60.2%. **Within the same artist, the effect vanishes**; artist history differentiates *across artists*, not reliably *which of that artist's tracks will chart*.
- **Instructor confirmation needed:** Course treatment of 5:1 case-control sampling to satisfy the correlation requirement and the inclusion rule around historical album/reissue dates. Do not finalize the pivot under an assumption that these are automatically compliant.

## Evidence and replication

- [Reproduction script](../scripts/09_artist_history_pilot.py) (run `python scripts/09_artist_history_pilot.py` after placing original source ZIPs under `data/raw`)
- [Pilot methods and numerical comparisons](artist_vs_song_pilot.md)
- MusicOSet: https://doi.org/10.5281/zenodo.4904639 ; archive methodology: https://marianaossilva.github.io/DSW2019/ ; expanded nonhits definition: https://marianaossilva.github.io/DSW2019/updates.html
