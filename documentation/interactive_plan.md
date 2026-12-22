# Part 7.5 — Planned interactive HTML versions of final figures

**Reconciled December 21, 2026 from the actual implementation.** This is the exact `documentation/interactive_plan.md` artifact requested by Prompt 7.5 in the course instructions. It reconstructs what is currently implemented; it **was not preserved as a prospective plan before development**. Original individual pre-analysis expectations are also not reconstructed as if they were recorded early.

The source data for all views are written by `scripts/12_build_artist_html.py` and `scripts/10_artist_submission.py` into a single `<script type="application/json" id="visual-data">` block in `docs/index.html`. They originate from `outputs/tables/artist_visual_data.json`, not from hard-coded manual observations. Every figure is drawn in native SVG.

| Report figure | EDA question(s) | HTML view | Interactive? | Reader action and visible effect | Required source aggregate or data subset | Why the interaction matters |
|---|---|---|---|---|---|---|
| Fig 1 — chart-history popularity distribution | #2 | `chart1` / `drawHist` | Yes | Hover a score-bin bar; tooltip shows category, popularity interval and n | `popularity_histograms` and `bin_edges_popularity` | See actual denominators/bin counts behind the two overlapping distributions. |
| Fig 2 — artist history vs popularity scatter | #3, #5 | `chart2` / `drawScatter` | Yes, **two filters** | `scatterExplicit` and `scatterCollab` filter/rebuild the plotted points; hover gives values and categorical metadata | `scatter_sample` (fixed-seed **2,200** display records, not the 592,784 regression rows) | Compare the historical relationship in explicit/nonexplicit and collaboration/solo groups without changing the fitted model. |
| Fig 3 — solo/collab grouped boxplots | #4 | `chart3` / `drawBox` | Yes | Hover a box; shows median and group n | `boxplot_groups` (all eligible observations) | Inspect imbalance and median without inferring from plot area. |
| Fig 4 — correlation heatmap | #6 | `chart4` / `drawCorr` | Yes | Hover cell; displays row/column variable names and exact Pearson r | `correlation_fields`, `correlation` | Avoid estimating coefficients purely by color. |
| Fig 5 — numeric observed vs fitted | #9 | `chart5` / `heatmap` | Yes | Hover a density cell for n and two numeric ranges | `actual_vs_fitted` aggregated bin counts and edges | Distinguish high-density fit regions from sparse outliers. |
| Fig 6 — numeric residual vs fitted | #9 | `chart6` / `heatmap` | Yes | Hover cell for sample count and ranges | `residual_vs_fitted` binned data | Quantify error spread and avoid assuming every color is equally supported. |
| Fig 7 — binary fitted probability by true class | #10, #11 | `chart7` / `drawProbability` | Yes | Hover a probability bin for class and count | `probability_edges`, `probability_histograms` | Reveal class overlap and weakness of 0.5 classification despite headline accuracy. |
| Fig 8 — high-popularity share by chart-history bucket | #8 | `chart8` / `drawBuckets` | Yes | Hover bar for percentage above threshold, group n and mean score | `history_buckets` | Show uncertainty due to unequal cohort sizes. |
| Additional explorer (not a ninth report figure) | #2, #4, #8 | `explorerChart` / `drawExplorer` | Yes, **two independent controls** | Two selects redraw a histogram **and** update selected-cohort summary numbers | `explorer` nine presummarized combinations | Let the editor inspect group size, mean and positive prevalence without accidentally recomputing on sampled display data. |

## Explorer controls and defaults

| Control | Starting value | Alternatives | Output changed |
|---|---|---|---|
| `explorerHistory` | `-1`, all artists | `0` no previous-year chart activity; `1` previously charted | Bar distribution, selected cohort n, mean, percent scoring ≥20 and caption |
| `explorerCollab` | `-1`, all tracks | `0` solo; `1` collaboration | The same SVG and summary/caption |
| `scatterExplicit` | `-1`, all tracks | `0` not explicit; `1` explicit | Fig. 2 scatter SVG and sample count |
| `scatterCollab` | `-1`, all types | `0` solo; `1` collaboration | Fig. 2 scatter SVG and sample count |

## Data size and honesty controls

The full regression analyzes **592,784 songs**. The 2,200-point scatter is explicitly a display sample, not an additional inferential analysis. Group summaries, correlations, fitted-model numbers and interactive explorer cohorts are calculated from the complete chronological cohort. The nine chart views use a compact set of binned/aggregated values and therefore do **not** insert 592,784 raw data points into the HTML. Chart figures do not load libraries, external fonts, PNGs or data via the network.

## Verified implementation

A December 21, 2026 Chromium test from the locally exported report observed **nine SVGs**, **four working selectors**, successful SVG changes for all four controls, **working tooltips on all eight report-linked figures plus explorer**, zero JavaScript exceptions and no horizontal overflow at **1400 px** or **390 px** viewport widths. A separate current GitHub-source check found the same nine chart containers, JavaScript draw functions, tooltip registrations and controls. Public Pages deployment previously succeeded, but we did not obtain an independent public internet browser session on the site in this audit.

See [figure-to-HTML mapping details](figure_html_interaction_plan.md), [EDA plan](eda_plan.md), [HTML file](../docs/index.html) and [source JSON](../outputs/tables/artist_visual_data.json).
