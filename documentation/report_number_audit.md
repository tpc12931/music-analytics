# Part 10.2 — Quantitative findings and report-number audit

**Reconciled December 21, 2026.** This audit checks the **quantitative claims and model coefficients** in the 13-page final Overleaf PDF against the versioned computed outputs. It is a reproducible source ledger, not an instruction to edit the numerical values by hand. The reviewed user-supplied export is `BUAN314_Artist_vs_Song_Final_Overleaf.pdf`; the separately compiled public GitHub PDF has matching corrected LaTeX content. This audit does not assert byte-identical PDF metadata.

**Primary computed source:** [`outputs/tables/artist_submission_results.json`](../outputs/tables/artist_submission_results.json). **Source of input row counts:** [`documentation/wrangling_log.md`](wrangling_log.md), [MusicOSet publisher archive checksums](data_provenance.md) and [the dated analysis script](../scripts/10_artist_submission.py). **Distribution and EDA sources:** [visual aggregates](../outputs/tables/artist_visual_data.json), [12 EDA tables](../outputs/tables/eda/). PDF figure/page/citation numbers are document identifiers, not measured observations.

## A. Source-checked claims in final report

| Numerical claim | Exact JSON key | Value as reported / rounded in paper | Where it appears |
|---|---|---:|---|
| Expanded MusicOSet total | `original_expanded.all` | 911,027 | Table 2, processing background |
| Pre-clean chronology eligible | `chronology_screen.rows_in_window_and_chronology_eligible_before_feature_cleaning` | 596,390 | Table 2 |
| Removed as incomplete | `chronology_screen.removed_due_to_missing_predictors_or_artist_id_after_chronology` | 3,606 | Table 2 |
| Complete fitted rows | `models_n` | 592,784 | Table 2, methods, all captions |
| Billboard-hit diagnostic count | `hit_n` | 1,638 | Table 2 |
| High-score songs | `popular20_n` | 66,399 | Table 2, binary model |
| High-score share | `popular20_share` | 11.2% | Binary-model explanation |
| Potential stored-release/date inconsistency | `chronology_screen.hits_with_chart_date_on_or_before_stored_release` | 7,653 | Cleaning methods |
| History correlation, numeric score | `r_artist_with_popularity` | 0.451 | Fig. 4 and discussion |
| History correlation, score>=20 | `r_artist_with_popular20` | 0.394 | Fig. 4 and discussion |
| History correlation, old Billboard label | `r_artist_with_billboard_hit` | 0.112 | Original-target diagnostic |
| Numeric OLS R² | `numeric_ols.r2` | 0.294 | Numeric model |
| Audio-only numeric R² | `audio_only_numeric_ols.r2` | 0.145 | Numeric benchmark |
| Numeric OLS RMSE | `numeric_ols.rmse` | 9.91 | Numeric model |
| Binary OLS R² | `binary_lpm.r2` | 0.217 | Binary model |
| Audio-only binary R² | `audio_only_binary_lpm.r2` | 0.100 | Binary benchmark |
| Classification accuracy at 0.5 | `binary_lpm.accuracy` | 89.90% | Table 3 and discussion |
| Majority baseline accuracy | `binary_lpm.majority_baseline` | 88.80% | Table 3 and discussion |
| Positive-class recall | `binary_lpm.recall` | 19.84% | Binary model |
| Below-zero fitted probabilities | `binary_lpm.predicted_below_zero` | 88,322 | Binary diagnostics |
| Above-one fitted probabilities | `binary_lpm.predicted_above_one` | 0 | Binary diagnostics |
| Fitted probabilities outside [0,1] | `binary_lpm.outside_0_1_share` | 14.90% | Binary diagnostics |
| True negatives | `binary_lpm.confusion.TN` | 519,754 | Table 3 |
| False positives | `binary_lpm.confusion.FP` | 6,631 | Table 3 |
| False negatives | `binary_lpm.confusion.FN` | 53,226 | Table 3 |
| True positives | `binary_lpm.confusion.TP` | 13,173 | Table 3 |

The confusion matrix sums to **592,784**. Above-score-20 positives sum to **66,399**; the baseline percentage is the share below the cutoff. All three quantities match `models_n`, `popular20_n`, and `binary_lpm.majority_baseline`, respectively.

## B. Both fitted equations — coefficient audit

Numbers below are the exact computed coefficients **rounded to three decimals** for display; prose in the report converts binary slopes into percentage points, using two-decimal display where appropriate. Intercept is `const`.

| Variable | Numeric OLS coefficient (Spotify points) | Linear probability coefficient (probability units) | Exact source key |
|---|---:|---:|---|
| `const` | 7.416 | 0.160 | `numeric_ols.coefficients.const`, `binary_lpm.coefficients.const` |
| `instrumentalness` | -3.291 | -0.068 | `numeric_ols.coefficients.instrumentalness`, `binary_lpm.coefficients.instrumentalness` |
| `loudness` | 0.325 | 0.009 | `numeric_ols.coefficients.loudness`, `binary_lpm.coefficients.loudness` |
| `energy` | -0.561 | -0.010 | `numeric_ols.coefficients.energy`, `binary_lpm.coefficients.energy` |
| `explicit_01` | 6.817 | 0.132 | `numeric_ols.coefficients.explicit_01`, `binary_lpm.coefficients.explicit_01` |
| `collab_01` | 4.653 | 0.093 | `numeric_ols.coefficients.collab_01`, `binary_lpm.coefficients.collab_01` |
| `artist_log_weeks_3y` | 2.892 | 0.068 | `numeric_ols.coefficients.artist_log_weeks_3y`, `binary_lpm.coefficients.artist_log_weeks_3y` |
| `artist_chart_active_1y` | 4.330 | 0.106 | `numeric_ols.coefficients.artist_chart_active_1y`, `binary_lpm.coefficients.artist_chart_active_1y` |

The paper's equations include all **seven non-intercept predictors**, and the signs agree with the computed tables. Coefficients are conditional in-sample associations; they do not establish causality, a usable real-time forecast, or independent target outcomes.

## C. Three scenario predictions

| Case | Prior three-year chart weeks | Fitted 0–100 score (rounded) | Fitted yes/no linear probability (rounded) | Exact source |
|---|---:|---:|---:|---|
| 1. New artist; ordinary track | 0 | 4.0 | 0.073 | `scenarios[0]` |
| 2. Returning artist; non-explicit collaboration | 12 | 20.4 | 0.446 | `scenarios[1]` |
| 3. Established artist; explicit solo track | 100 | 28.5 | 0.623 | `scenarios[2]` |

Both scenario outputs come from the same fitted equations with scenario-specific feature values in the respective JSON object. These are mathematical model illustrations, not calibrated song-release predictions.

## D. Figure and group values

- **Eight current figures**: `outputs/figures/11_*.png` through `18_*.png`; PDF Figure 1–8 and the HTML `chart1`–`chart8` are matched in [figure map](figure_html_interaction_plan.md).
- **Display-only scatter**: 2,200 sampled songs, not 2,200 total model rows. Source `artist_visual_data.json.scatter_sample`.
- **Historical bucket: zero prior weeks:** **460,937** songs; high-popularity rate **5.2%**, average later score **3.15**.
- **Historical bucket: 105+ weeks:** **6,171** songs; high-popularity rate **76.9%**, average later score **34.84**.
- **Year/time windows:** 2010–2018 cohort and 28-day prior-chart buffer are specified by the analysis pipeline, not inferred from later outcomes.
- **Publisher identity/date:** MusicOSet v2, Silva, Mota and Moro (2019), [Zenodo DOI](https://doi.org/10.5281/zenodo.4904639). Publication years and bibliographic identifiers are sourced from the publisher and reference list rather than a model table.

## E. Two audit exception lists

**Claim-number/source mismatches among the explicitly enumerated values above:** **None found.**

**Quantitative claims lacking a source among the explicitly enumerated values above:** **None found.**

**Scope limitation:** These lists cover the listed substantive model, cohort, coefficient, scenario and bucket claims; they are **not** a formal machine-generated inventory of every numeral in every sentence, citation label or page number. The original professor's Prompt 10.2 asks for *every* number and two empty lists; if literal word-by-word completeness is required, an additional full-text-number extraction and student review would still be needed. We do not represent that stronger audit as done.

## F. Research validity does not follow from a matching number

The two outcomes are not independent: yes/no popularity≥20 was selected **after examining** the same later Spotify numeric popularity. Both R² values, accuracy and correlations are in sample; historical chart-history features are affected by source release-date uncertainty. Numerical consistency is **not** instructor approval of the research design, validation of a future release forecast or proof of causal effect.
