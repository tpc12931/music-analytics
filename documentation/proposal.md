# BUAN 314 — current Artist vs. Song research proposal and data viability scorecard

**Updated December 18, 2026.** This is the current proposal for the report and HTML. Original audio-only question retained in `documentation/legacy_audio_proposal.md`. The user reports the instructor has **waived oral presentation and recording**; whether slides are separately required is not verified. The postmortem and final research deliverables still apply.

## Central research question

Does an artist's established chart history explain later Spotify popularity beyond the song's musical characteristics?

## Descriptive business problem statement

A music-discovery editor needs to know whether recorded 2010–2018 songs by artists with more prior Billboard-derived chart exposure differ in their **later Spotify popularity (0–100 points)** and historical chart presence, and how these differences vary by acoustic energy, loudness, instrumentalness, explicit label and solo/collaboration status. The **unit is one recorded song**, within the MusicOSet expanded catalog's chronology-screened cohort. The value is more informed human review of candidates for limited spotlight opportunities, not an automated success forecast.

## Predictive business problem statement

At a song's **recorded release date**, a discovery editor wants two retrospective estimates based only on song metadata and earlier artist-chart activity: **(1) the later Spotify popularity score (0–100)** and **(2) whether that same collected score is at least 20 (yes/no)**. The binary threshold was selected after exploring the data; it is derived from the numeric outcome and is **not independent evidence of success**. Both models use ordinary least squares and the same 592,784 processed source songs, evaluated in sample as the professor's instructions specify. The data do not demonstrate actual release-day forecasting.

## Prescriptive business problem statement (proposal only)

A discovery editorial lead controls **which candidate songs receive a fixed weekly number of human-review slots**, with the proposed objective to maximize useful, diverse discoveries and constraints on **staff hours and artist/category representation**. The available historical models are not adequate for autonomous promotion decisions; prospective validation and editorial-outcome measurements would be necessary before implementing an optimization.

## Data source viability scorecard — revised outcomes

| Required criterion | Assessment | Evidence and caveat |
|---|---|---|
| Access | Pass | MusicOSet v2 hosted publicly by original authors on Zenodo record 4904639. A reproducible retrieval script downloads the two original publisher archives. |
| License | **Concern** | Publicly downloadable academic research archive, but a specific explicit redistribution grant has not been verified. Raw source ZIPs are excluded from public GitHub and study cites publisher. Confirm reuse terms if the course interprets this as mandatory proof. |
| Relevance | **Pass with caveat** | Spotify score is numeric outcome and score >=20 is binary outcome; pre-release-plausible artist/audio predictors present. Both targets are derived from one popularity measure, but on December 21 the student reported that Professor Levkoff verbally approved the current binary regression model. The research limitation remains; no written faculty confirmation is attached. |
| Granularity | Pass | One unique song per row. |
| Size | Pass | 911,027 unique source records; 592,784 complete, chronology-screened analysis songs. |
| Variable mix | Pass | Three numeric song predictors (instrumentalness, energy, loudness), two categorical indicators (explicit and collaboration), two historical artist indicators and categorical binary target. |
| Correlation | **Pass with caveat** | Prior artist three-year chart history r≈+0.451 with numeric Spotify popularity and r≈+0.394 with popularity >=20 in the 592,784 unsampled cohort. Original Billboard hit target was weaker (r≈+0.112); do not substitute it without revisiting feasibility. Threshold selected post hoc. |
| Documentation | Pass | Original publisher dataset definitions plus `documentation/codebook.md` covering derived variables. |
| Provenance | Pass | Original Silva, Mota and Moro publication, DOI and verified publisher MD5 checksums in `documentation/data_provenance.md`. |
| Privacy/ethics | Pass with caveat | Analysis publishes no artist names or listeners' personal identifiers. Song/artist IDs occur in source and are only used for joins and de-duplication. Public GitHub excludes the raw tables; no scraping against service terms is required. |
| Room to grow | Concern | Editorial review-slot decision and staffing constraint are credible, but actual human-review outcome/marketing data are not available for validated optimization. |

A **concern is not a pass to hide**. The source design and binary-target independence should be reviewed with the instructor; keep the findings caveated until resolved.

## Timing and selection audit

- Source calendar spans 1995–2019; current cohort is recorded 2010–2018 song releases with chronology screening.
- 7,653 originally labeled Billboard hits first charted on or before the source's stored release date, potentially because of reissues or album dates. They were excluded from chronology-safe pilot if affected. Source date is *not guaranteed first release*.
- Artist history uses chart weeks **ending at least 28 days before recorded release** and does not use later Spotify artist popularity/follower snapshots.
- No case-control hit/non-hit rebalancing in current main analysis. The historical 5:1 study is archived as a pilot and cannot supply calibrated hit chances.
- Later Spotify popularity is a collection-time snapshot, not streams at release; both required OLS outcomes are cross-sectional and **in sample**.
- True positive count for popularity>=20 is 13,173; in-sample classification accuracy 89.90% vs 88.80% baseline, with 19.84% recall. Interpret the baseline and false negatives candidly.

## Reproduction and supporting artifacts

- Data publisher: https://doi.org/10.5281/zenodo.4904639
- Expanded dataset history: https://marianaossilva.github.io/DSW2019/updates.html
- Code and diagnostics: `scripts/10_artist_submission.py`, `outputs/tables/artist_submission_results.json`.
- Data processing: `documentation/wrangling_log.md`; model details: `documentation/artist_submission_method.md`.
- Rubric: original uploaded BUAN 314–370 project instructions Parts 1–13, subject to instructor's reported oral-presentation waiver.
