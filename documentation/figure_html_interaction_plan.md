# Visualizations and interactive controls

The standalone HTML contains the same eight research figures as the report and slides. Chart element IDs are retained for compatibility. The visible order follows the report.

| Figure | Subject | HTML element | Data | Reader action |
|---|---|---|---|---|
| 1 | Score distributions | chart1 | popularity_histograms | Inspect counts for each activity group |
| 2 | Chart weeks and score | chart2 | scatter_sample | Filter by explicit status and collaboration, then inspect individual points |
| 3 | Grouped scores | chart3 | boxplot_groups | Compare medians and sample sizes |
| 4 | Prior chart weeks | chart8 | history_buckets | Read threshold rates and denominators |
| 5 | Correlation matrix | chart4 | correlation | Read any of the 144 coefficients |
| 6 | Actual and fitted scores | chart5 | actual_vs_fitted | Read the number of songs within a score interval |
| 7 | Errors and fitted scores | chart6 | residual_vs_fitted | Inspect positive and negative errors |
| 8 | Linear probability | chart7 | probability_histograms | Inspect class counts on either side of 0.5 |

The explorer recomputes a histogram, n, mean score and share scoring at least 20 using nine full-cohort groups. The scatterplot displays a deterministic sample of 2,200. Only the scatter uses this subsample. Embedded aggregates come from outputs/tables/artist_visual_data.json. The Python validation recomputes subgroup means and rates. The Node test runs the page logic with a simulated DOM, which does not verify mobile layout.
