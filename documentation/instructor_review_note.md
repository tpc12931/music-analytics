# Instructor clarification — revised Artist vs Song question (December 7, 2026)

This replaces the **earlier 5:1 sampling question** for the previous Billboard-hit model. The revised main analysis uses **592,784 unbalanced/unsampled records** from MusicOSet's chronology-screened 2010–2018 catalog, keeping the published observed hit rate rather than artificially altering it.

## Proposed two targets

1. **Numeric ordinary least squares:** Retrospective Spotify popularity snapshot, 0–100.
2. **Binary ordinary least squares / linear probability model:** Whether that **same Spotify snapshot is at least 20**. The 0/1 outcome has 66,399 positives (11.2%) among the 592,784 selected songs. This threshold was identified **after exploring data**, not committed in advance. The binary and numerical targets are mechanically related, so the two regressions do **not** represent independent definitions of success.

The artist-history predictor is derived from weekly published Billboard artist-chart records ending at least 28 days before the recorded song release date; audio/metadata predictors are instrumentalness, loudness, energy, explicit status and solo/collaboration. Release dates with contradictory chronology were screened; artist features are not the 2019 Spotify artist popularity snapshot.

The Pearson correlation for **prior artist chart history versus numerical Spotify popularity is r≈+0.451** and versus the yes/no score≥20 label **r≈+0.394** in the unsampled analysis cohort. These meet the approximate 0.20 viability screen. The earlier Billboard hit yes/no label reaches only **r≈+0.112** for the same artist-history predictor in this population; the initial 5:1 sample changed prevalence and is no longer the principal analysis.

Both current models are fit and evaluated in sample, using ordinary linear regression as directed. This is not a validated future hit forecast and the Spotify score was collected after release.

## Suggested concise professor question

> My revised BUAN 314 project compares historical artist-chart success and song audio characteristics using MusicOSet. I kept the 592,784-row chronology-screened sample without rebalancing hits. The numeric target is the later Spotify popularity score (0–100). To meet the assignment's binary-target and correlation requirements, I defined the second outcome as whether that same score is at least 20. Artist history correlates with these outcomes at +0.451 and +0.394, respectively. I disclose that the threshold is post hoc and that both targets derive from one measure. Is that acceptable as the assignment's separate yes/no model, or must the yes/no target represent an independent event?

**Decision is reserved for the instructor and student.** If the professor requires an independent binary outcome, the current main model design needs revision; do not submit under an implied approval. The old 5:1 Billboard hit model is retained in the repo for transparency only.

Full audit and numerical derivations: `documentation/artist_submission_method.md`, `outputs/tables/artist_submission_results.json`, `documentation/submission_checklist.md`.
