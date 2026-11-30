# Expanded MusicOSet hit-vs-nonhit research screen — 2026-11-18

## Source provenance and status

- Original researchers: Mariana O. Silva and colleagues; original MusicOSet page: https://marianaossilva.github.io/DSW2019/
- Expanded dataset page: https://marianaossilva.github.io/DSW2019/updates.html
- Files linked by the publisher:
  - `hits_dataset.csv`: https://marianaossilva.github.io/DSW2019/assets/data/hits_dataset.csv (about 2.19 MB)
  - `nonhits_dataset.zip`: https://marianaossilva.github.io/DSW2019/assets/data/nonhits_dataset.zip (compressed archive containing `nonhits_dataset.csv`, described as 173 MB)
- Publisher-reported corpus: 911,027 rows: 11,959 hits and 899,068 non-hits. These are SOURCE CLAIMS, not yet verified against downloaded files.
- Data were drawn from the Billboard Hot 100 and Spotify, with non-hits obtained from other songs by artists already appearing in the hit sample. See Silva et al. (2023), Collaboration-Aware Hit Song Prediction, DOI: 10.5753/jis.2023.3137.
- Operational block: attempts to retrieve the two files using remote page extraction and direct container transfer failed. The user-provided original metadata and popularity ZIPs contain a different, heavily chart-selected dataset and do not substitute for these expanded files.

## Critical interpretation

- `hit = 1` means the song appeared at least once on Billboard's weekly Hot 100; `hit = 0` means the included song by a hit-associated artist was not observed on that chart. It is not proof of financial failure, zero streams or a lack of audience.
- The negative sample excludes many artists with no Billboard appearance. Statements about all released songs or all emerging independent artists would be unsupported.
- The raw prevalence of hits within the reported collection is 11,959 / 911,027 = 1.31%, so a classifier predicting all non-hits would show approximately 98.69% training accuracy. This is a required baseline under the course rubric, not evidence of a good model.
- The professor requires two distinct targets, one continuous/numeric and one binary, both fit using ordinary least squares without a holdout. The expanded files must first be inspected to verify a genuine numeric target (e.g. pre-specified popularity score or chart placement), and to ensure it is not merely a recoding of the hit label. A derived 0/100 chart score for non-hits risks being trivially linked to classification and must not be approved automatically.
- No claim about prediction **before virality** can be made unless feature timestamps establish that predictors existed at the chosen forecast moment. Some Spotify-derived artist popularity and chart history might have been measured AFTER release and would leak outcomes.

## Work completed

- Verified the original publisher's expanded-dataset page and exact two download addresses.
- Verified population counts and negative-sample collection scheme against the researchers' 2023 paper.
- Screened an independent alternative, HSP-S/HSP-L at https://zenodo.org/records/5383858 (HSP-S contains 7,736 songs with both play/listener counts and hit status; parquet archives are much larger and also unavailable locally). This is a potential fallback if the expanded MusicOSet material cannot meet the numeric-target requirement.
- Identified feasible song-level predictors described in the source paper: duration, loudness, tempo, acousticness, danceability, energy, instrumentalness, valence, release date, album type, explicit flag, number of artists and album track count. Their presence, coding, missingness and timestamp viability in the actual expanded CSVs remain UNVERIFIED.

## Next read-only validation when files are present

1. Check file byte length and SHA256, parse CSV with proper quoting and detect encoding/delimiters.
2. Count rows, distinct IDs, duplicate IDs and missing values per column separately for hits and non-hits; compare against publisher's 11,959/899,068.
3. Inspect the precise definition and distribution of each plausible numeric target. Require a defensible continuous outcome rather than inferring a numeric value from chart absence.
4. Enumerate numeric and categorical fields and map every candidate predictor to a documented source field.
5. Audit time leakage: reject popularity scores measured after hit status and fields computed using eventual Billboard performance.
6. Compute the full correlation matrix and target correlations; show strength, sample counts, and group-average sanity checks.
7. Produce the exact 11-item professor viability scorecard with pass/concern/fail. Do not clean or fit final models before the analyst approves the cleaning plan.

## Course-specific decision point

The academic project is presently **not cleared** for a full original hit-vs-flop analysis. The two expanded files are missing locally, numeric-target validity and covariate timing are unverified, and the dataset license for redistribution is not documented in the readable source display. These are research blockers, not assumptions to fill in.