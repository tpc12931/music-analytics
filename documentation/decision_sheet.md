# BUAN 314 | Approved analytical decisions A–F

**Approved by student: November 18, 2026.** The approval covers the methodological choices below. It is not a claim of instructor approval or proof of future forecasting accuracy.

| Decision | Approved choice | Consequence |
|---|---|---|
| **A — Population and sampling** | Keep all 11,959 publisher-labeled Billboard hits; sample 59,795 non-hits using seed 314 (5:1). | 71,754 initial records. The 16.67% hit share is artificially high compared with the source's ~1.31%, so fitted scores cannot be interpreted as population hit probabilities. |
| **B — Missing values** | Parse missing audio measurements as missing and drop complete-case failures for the two model outcomes and predictors. | 343 sampled non-hits excluded; 71,411 usable rows. Missingness is not treated as zero. |
| **C — Outcomes and predictors** | Numeric OLS predicts Spotify popularity snapshot (0–100). Binary OLS linear-probability model predicts the publisher's Hot 100 hit label. Use instrumentalness, loudness, energy, explicit flag, and collaboration flag. | Both models use identical processed rows; no train/test split per professor. |
| **D — Categorical encodings** | Encode explicit content and collaboration as 0/1; retain original definitions. | Both numeric and categorical predictors are represented. |
| **E — Weekly chart records** | For 13 duplicated song-week entries keep the highest rank score; do not interpret absent weeks as zero streams. | Separate historical chart longevity analysis, with 2,479 songs in 2010–2018. |
| **F — Interpretation** | Describe the models as retrospective and evaluated in sample. Treat chart longevity as descriptive, not a daily-stream forecast. | No claim to predict first-day virality or future price movement. |

## Reproduced results

- Spotify popularity: OLS R² **0.168366**, in-sample RMSE **16.505**.
- Billboard hit: linear-probability OLS R² **0.062333**.
- At cutoff 0.5: accuracy **83.253%** versus **83.253%** always-nonhit baseline; **zero correctly predicted hits**.
- Predicted hit scores outside [0, 1]: **6.624%**.
- Results are **not** reliable new-song forecasts, and the class-imbalanced original corpus does not satisfy the course's approximate correlation screen using only the approved pre-outcome variables.

**Student's authorization:** "I approve decisions A–F in the BUAN 314 decision sheet, including the documented 5:1 sampling strategy and its limitations."

**Outstanding academic question:** Whether the instructor accepts 5:1 sampling as a valid way to satisfy the viability-screening criterion. It should be disclosed as sensitivity analysis, not a concealed workaround.
