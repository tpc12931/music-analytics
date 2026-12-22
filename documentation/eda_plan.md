# Exploration plan and actual findings — revised Artist vs Song study

## What I expected

*Recalled on December 22, 2026, after the analysis.*

I expected an artist’s popularity to be correlated with how popular a song became. I didn’t expect the artist’s chart history to matter more than the characteristics of the song itself.

I had worked with music data in COMP 351, Foundations of Artificial Intelligence. My team compared three ways to recommend songs. The popularity baseline ranked songs by how often people listened to them overall. The autoencoder learned patterns in listening histories, and association rules picked up which songs people tended to listen to together. We tested whether each method could recover songs we had hidden from a listener’s history. In this project, the question was how a song scored across Spotify.

## Comparison with the results

In the [correlation table](../outputs/tables/eda/03_correlations_with_popularity.csv), the correlation between log prior chart weeks and later Spotify score was 0.451. The largest absolute correlation among the five individual song characteristics was 0.261 for explicit content. The strongest acoustic feature was instrumentalness at −0.247. The comparison supports the expected relationship and shows why its strength was surprising. It does not establish a causal effect or compare artist history alone with all five song features taken together.

No dated pre-analysis worksheet or predictor-by-predictor slope expectations were recovered. The table distinguishes the recalled expectation from the original record. All findings use the MusicOSet v2 cohort of 592,784 tracks unless a smaller group is specified.

| # | Traceable sub-question | Evidence / variables | Plot form or numerical summary | Expectation and timing | What the data found |
|---:|---|---|---|---|---|
| 1 | How large is the later Spotify popularity measure overall? | `popularity`, `popular20` | Histogram + mean and positive share | Not recorded before analysis | 66,399 of 592,784 (11.20%) reached 20. Mean 5.70, median 0, SD 11.79. |
| 2 | Do recently charting artists have different later score distributions? | artist active 1y × popularity | Overlapping density histograms (Fig. 1) | Recalled Dec 22: expected a relationship, with no specific group difference stated. | Active artists 18.77 (69,106 songs), inactive 3.97 (523,678). |
| 3 | Does prior artist history correlate more with later popularity than song audio traits? | 7 predictors × numeric popularity | Pearson r table (CSV 03), scatter (Fig. 2) | Recalled Dec 22: expected a correlation, but did not expect artist history to outweigh song characteristics. | Log history r = 0.451 versus instrumentalness −0.247, loudness 0.238 and energy 0.163 (592,784). |
| 4 | Does the artist-history association appear within both solo and collaboration groups? | recent artist activity × collaboration × numeric popularity | Four-group boxplots (Fig. 3) | Not recorded before analysis | Inactive to active median scores for solo songs 0 to 12 (491,629 and 58,814), collaborations 4 to 22 (32,049 and 10,292). |
| 5 | Is the relationship visible among both explicit/nonexplicit and solo/collaborative tracks? | artist log history × popularity × explicit × collaboration | Three-plus-variable scatter (Fig. 2; n=2,200) | Not recorded before analysis | Among non-explicit solo tracks the share at 20 or higher was 5.54% (474,519 inactive) versus 36.76% (51,715 active). Explicit collaborations show 31.58% (6,809) versus 63.06% (3,400). See tables 05 and 15. |
| 6 | Which predictors are correlated with both outcomes and each other? | numeric, yes/no target + all predictors | Full correlation table and heatmap (Fig. 5) | Not recorded before analysis | Log history r = 0.451 with score, 0.394 with threshold and 0.760 with recent activity (592,784). Tables 06 and 16. |
| 7 | How does historic Billboard entry vary with prior artist-chart activity? | original `hit` label × chart-week category | Historical hit-share numerical table | Not recorded before analysis | Billboard hit rate 0.074% without prior weeks (460,937) and 7.746% with 105+ weeks (6,171). |
| 8 | Does the fraction above score 20 change across artist-history buckets? | five chart-exposure categories × popular20 × group n | Bars (Fig. 4) | Not recorded before analysis | 5.21% of 460,937 compared with 76.89% of 6,171 in the same endpoint groups. |
| 9 | How much numeric variation remains after fitting? | score observed × fitted × residual | 2D density & residual heatmaps (Fig. 6 and 7) | Not recorded before analysis | R² 0.2936, RMSE 9.91 over 592,784 songs. |
| 10 | Does the yes/no model identify positive songs beyond a trivial baseline? | fitted probability, actual popular20 | Probability density + 2×2 confusion (Fig. 8) | Not recorded before analysis | 13,173 true positives, 53,226 misses, 6,631 false positives and 519,754 true negatives. |
| 11 | How often does the linear probability model leave the [0,1] interval? | fitted popular20 values | Diagnostic table, distribution (Fig. 8) | Not recorded before analysis | 88,322 of 592,784 below 0, none above 1. |
| 12 | Does the result depend strongly on the post hoc Spotify cutoff? | thresholds 20,25,30,35,40,45,50 × artist history | Threshold-sensitivity table, CSV 12 | Not recorded before analysis | Across 592,784 rows, correlation fell from 0.394 at 20 to 0.217 at 50. |
| 13 | How do recorded release years compare? | Release year and score | Table 14 | Added after analysis | 2013 mean 2.65 (132,319), 2017 mean 10.40 (45,844). This compares cohorts at one snapshot. |
| 14 | How are the predictor values distributed? | All 12 numerical fields | Tables 13, 19, 20 | Added after analysis | All 592,784 observations complete. Loudness median −9.431 dB and range −60 to 1.503 dB. |


[Distributions](../outputs/figures/variable_distributions.png) and [all tables](../outputs/tables/eda). The pilot used a different label and sampling scheme. Differences against that screen combine cohort selection and outcome changes, so the effect of cleaning alone cannot be isolated from those historical results.
