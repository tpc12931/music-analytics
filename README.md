# Does the Artist Matter More Than the Song?
### USD BUAN 314–370 · MusicOSet research project · December 19, 2026

**Research question:** Does an artist's prior Billboard-derived chart history explain later Spotify popularity beyond a song's acoustic features and release metadata?

**Current status:** The research report, analysis code, interactive HTML, figures, reproducibility materials, and the student's **completed AI-assistant postmortem** are in this public repository. The student has supplied the updated final 13-page Overleaf PDF; GitHub's report PDF was independently compiled from the same revised LaTeX source. The instructor expressly waived the recorded presentation. **Instructor update (student report, December 21):** Professor Levkoff verbally approved the binary regression model. The outcome remains a post hoc threshold of the numeric target rather than an independent measure of success; this limitation is disclosed. These models are retrospective, not validated release-day forecasts.

## Instructor's updated final submission instructions — December 18, 2026

The professor has now expressly waived the self-recorded presentation; the recording link is **not required for an A**. The final project must stay in this **public GitHub repository for at least two weeks after submission**. **Submission is by email**: send the repository link to Professor Steven Levkoff with the **exact subject `BUAN 314 / 370 PROJECT F26`**. Professor's USD directory lists `slevkoff@sandiego.edu`; the quoted class announcement typed `slevkoff@sandiego.com` instead, so **verify the recipient address against the original sender/course directory before emailing**. Retain all deliverables in the README, including the completed personal AI reflection, report, interactive HTML and replication files. The slide PDF remains available as supplementary material. Do not make the repository private until at least two weeks after actual submission.

## Start here: project deliverables

| Deliverable | Public repository location | Status |
|---|---|---|
| Static report PDF | [report/report.pdf](report/report.pdf) | Final report generated from the revised LaTeX; the student's 13-page final Overleaf export was independently checked |
| Overleaf one-click import archive | [report/BUAN314_Artist_vs_Song_Overleaf.zip](report/BUAN314_Artist_vs_Song_Overleaf.zip) | Includes `main.tex` + exactly 8 research figure PNGs |
| Editable LaTeX source | [report/report.tex](report/report.tex) | Generated from `artist_report_template.tex` and verified numeric JSON |
| Live standalone interactive HTML | **https://tpc12931.github.io/music-analytics/** | Same 8 figure findings rebuilt in inline CSS/JavaScript/SVG; works offline |
| Self-contained HTML source | [docs/index.html](docs/index.html) | 8 views; scatter filters, tooltips and a two-control explorer |
| Slide deck (editable, retained for reference) | [slides/buan314_presentation_draft.pptx](slides/buan314_presentation_draft.pptx) | Available; oral presentation reportedly waived by instructor |
| Slide PDF | [slides/buan314_presentation_draft.pdf](slides/buan314_presentation_draft.pdf) | All 8 report figure files represented |
| Optional presentation timing / cues | [slides/presentation_timing.md](slides/presentation_timing.md) | Retained as reference; recording reportedly waived |
| AI partnership postmortem | [documentation/postmortem.md](documentation/postmortem.md) | **Complete:** 15 student-selected ratings, cited task evidence, and six student-written answers (600 words) |
| AI prompt log | [documentation/prompt_log.md](documentation/prompt_log.md) | 21 recovered project interactions, six earlier source summaries, eight documented loops, three evidence counts; gaps marked rather than invented |
| Standing project rules | [CLAUDE.md](CLAUDE.md) | Part 3 rules file added retrospectively December 21; logs and evidence must continue to be recorded for future prompts |

**Project repository:** https://github.com/tpc12931/music-analytics

## Three linked business statements

**Descriptive.** A music-discovery editor needs to describe how recorded 2010–2018 song releases differ in later Spotify popularity and historical Billboard appearance according to prior artist-chart activity, instrumentalness, loudness, energy, explicit status, and collaboration. Each observation is a song, not a stream or market week.

**Predictive.** At the recorded release date, estimate (a) later Spotify popularity snapshot (0–100), and (b) whether that same snapshot reaches 20 or more (yes/no), based on five acoustic/metadata and two dated artist-history features. Both are ordinary least squares on the same 592,784 observed/fitted rows; the yes/no fit is a linear probability model at a 0.5 cutoff. These are **retrospective explanations**, not time-forward predictions. The binary outcome is a thresholded version of the numeric outcome, not independently defined success.

**Prescriptive proposal only.** An editorial manager might allocate a fixed number of weekly listening/spotlight review slots to candidates, maximizing useful discovery while meeting staffing and representation/breadth constraints. **No optimization is implemented**, pending real prospective data and a demonstrably useful model.

## Read the findings and limitations first

- [Current final rubric audit (December 21): verified deliverables and remaining student actions](documentation/swarm_audit_2026-12-21.md)
- [Earlier audit (December 19, preserved for project history)](documentation/final_submission_audit_2026-12-19.md)

- [Current study methodology and detailed results](documentation/artist_submission_method.md)
- [Original-data folder and checksum retrieval instructions](data/raw/README.md)
- [Regenerated processed data folder and its validator](data/processed/README.md)
- [12-question exploration plan](documentation/eda_plan.md) — honestly identifies missing contemporaneous student prior expectations
- [Original Artist vs Song pilot](documentation/artist_vs_song_pilot.md) — old 5:1 Billboard label comparisons, *not* official current model outcomes
- [Original sampling/viability audit](documentation/expanded_dataset_validation.md)
- [Revised professor-direction review](documentation/submission_checklist.md)
- [Original full audit](documentation/artist_vs_song_rubric_audit.md) — historical before the revised threshold, see new checklist for current status

### Main figures and numerical results

- [All generated figures](outputs/figures/) — figures `11_` through `18_` are the **eight revised report figures**; files `01_`–`10_` are legacy/sensitivity context
- [Eight figure-to-HTML mappings and interactive chart test evidence](documentation/figure_html_interaction_plan.md) — explicitly documents at least three interactive views and the two-control explorer
- [Required Part 7.5 interactive plan (views, controls, source aggregates)](documentation/interactive_plan.md)
- [Quantitative report number/source audit](documentation/report_number_audit.md)
- [December 21 multi-pass final rubric audit](documentation/swarm_audit_2026-12-21.md)
- [Current model metrics, equations and three scenarios](outputs/tables/artist_submission_results.json)
- [Reproducible figure/explorer aggregates](outputs/tables/artist_visual_data.json)
- [Twelve numerical EDA summary tables](outputs/tables/eda/)
- [Historical pilot output](outputs/tables/artist_history_pilot_results.json)

In the revised unsampled cohort, the numeric Spotify popularity OLS has **R² 0.294**, versus **0.145** for audio alone; RMSE is **9.91** score points. Binary score≥20 classification accuracy at the required cutoff is **89.90%** vs **88.80%** always-below-threshold; positive-class recall is **19.84%**, with **14.90%** of fitted linear probabilities outside [0,1]. Historical artist-chart history has Pearson r **+0.451** with the numeric snapshot and **+0.394** with the binary indicator. These are in-sample, retrospective, noncausal associations.

### Critical comparison to original project

The older result **83.25% historical Billboard hit accuracy with zero hits identified** belongs to the old 71,411-row *5:1 case-control* model, not to the new 592,784-row **unsampled** cohort. For the original Billboard label, artist history has r≈0.112 on the revised cohort and still fails the professor's approximate |r|≥0.20 screening criterion. Changing the binary target to a later Spotify score≥20 meets the correlation threshold without resampling, **but the two target definitions are mechanically related**, a limitation disclosed even though the student reports the professor verbally approved this binary model. This shift was made during exploratory analysis and is clearly marked as post hoc.

## Original publisher source, ethics, and license

MusicOSet v2, Silva, Mota and Moro (2019): **https://doi.org/10.5281/zenodo.4904639**. More context: https://marianaossilva.github.io/DSW2019/updates.html.

The only required input archives are `additional.zip` (publisher MD5 `88626a90c7f4bdf0cfdb6c39a2c2fd31`) and `musicoset_popularity.zip` (MD5 `f14c16252f1cb3af49f5f8fad56deaaa`); the master script downloads and validates both. The raw archive contents are **not** copied into this public repository, pending explicit verification of dataset redistribution rights. Source methods, the 24-column dictionary, row accounting, and nonhit population limitations are recorded in [data audit](documentation/data_audit.md), [codebook](documentation/codebook.md), and [wrangling log](documentation/wrangling_log.md).

## Reproduce the entire revised study in five steps

1. Clone or download this repository.
2. Install **Python 3.13**, **Node.js 22**, `pdflatex` (TeX Live), and LibreOffice for converting PowerPoint to PDF.
3. In the repository root, run `python -m pip install -r requirements.txt` and `npm install`.
4. Run **`bash run_all.sh`** (downloads publisher ZIPs automatically if not already in `data/raw`, verifies MD5, regenerates outputs and checks consistency).
5. Inspect `report/report.pdf`, `report/BUAN314_Artist_vs_Song_Overleaf.zip`, `docs/index.html` (open without internet), `slides/buan314_presentation_draft.pdf`, and the audit messages.

The master workflow now also writes and validates an **analysis-ready 592,784-row, 15-column compressed song file** in `data/processed/`; it is intentionally ignored and recreated on every clean run, not distributed publicly. The [complete processed-variable codebook](documentation/codebook.md) lists observed ranges, 0% post-cleaning missing shares, source columns and derivations. Publisher archives are downloaded only to the ignored working tree. `BUAN_DATA_DIR`, `BUAN_EXPANDED_ZIP`, and `BUAN_WEEKLY_ZIP` optionally specify predownloaded source files. The master script does not require manually pasting results or building a second sample. GitHub Actions uses the same script and commits only regenerated derived assets.

**Exact recorded dependency versions:** Python `3.13.5`; pandas `2.2.3`, numpy `2.3.5`, matplotlib `3.10.8`, statsmodels `0.14.6`, Node `22.16.0`, PptxGenJS `4.0.0`; see `requirements.txt`, `package.json`. Local figure and report tests used an installed TeX Live with `pdflatex` and LibreOffice. A stranger can restore exact Python/Node dependencies; `pdflatex` and LibreOffice distributions may vary, so PDF metadata need not be byte-identical.

### Script table (run order, inputs, outputs and packages)

| Step | Script | Inputs | Outputs | Dependencies |
|---:|---|---|---|---|
| 0 | `scripts/00_get_sources.py` | Zenodo source URLs or input ZIPs; publisher MD5 | ignored `data/raw/*.zip` | Python standard library |
| 1 | `scripts/10_artist_submission.py` | both publisher ZIPs | 15-column `data/processed/song_model_2010_2018.csv.gz`, model/visual JSON, 8 PNGs `11_`–`18_` | pandas, numpy, statsmodels, matplotlib |
| 1a | `scripts/16_validate_processed.py` | generated cleaned CSV and model JSON | Strict validation of uniqueness, all 15 ranges/categories, missingness, count, data lineage and correlations | pandas, numpy |
| 2 | `scripts/11_build_artist_report.py` | model JSON and LaTeX template | `report/report.tex` | Python standard library |
| 3 | `scripts/14_eda_tables.py` | model and visual JSON | 12 `outputs/tables/eda/*.csv` | Python standard library |
| 4 | `scripts/12_build_artist_html.py` | hand-authored HTML/CSS/JS template and visual JSON | `docs/index.html` (offline single file) | Python standard library |
| 5 | `slides/build_artist_slides.js` | model JSON and 8 PNGs | 21-slide `.pptx` | Node, PptxGenJS |
| 6 | `pdflatex report.tex` (twice) | LaTeX source + 8 PNGs | `report/report.pdf` | TeX Live |
| 7 | LibreOffice headless conversion | PPTX | PDF slides | LibreOffice |
| 8 | `scripts/13_package_overleaf.py` | report source, 8 PNGs | Overleaf-import ZIP | Python standard library |
| 9 | `scripts/15_verify_submission.py` | figures, model stats, report, HTML, slides | pass/fail cross-artifact checks | Python standard library + `pdfinfo` |

Legacy older study scripts (`01_`, `02_`, `05_`–`09_`, `reproduce_models`, `reproduce_longevity`, and previous `slides/build_slides.js`) are retained for reproducibility/academic history and **are not part of the revised final master pipeline**. The project also retains the original sampling approval sheet and authentic prompt-log history; source data are never overwritten. The automatic GitHub build is configured under `.github/workflows/build-course-artifacts.yml`.

## Final review and submission steps

- [x] **AI postmortem:** The student supplied their chosen ratings and personally written responses, which are now published in [documentation/postmortem.md](documentation/postmortem.md). The six written answers total **600 words**, within the required 500–800.
- [x] **Oral recording:** Professor Levkoff expressly waived self-recording. A recording link is not required for an A; slides remain available as supplementary project material.
- [ ] **Research interpretation:** Review the model conclusions and documented limitations. The original exploratory expectations were not recorded before the final analysis and must not be invented retroactively.
- [x] **Binary-outcome approval (student report):** Student reports that Professor Levkoff verbally approved the current binary regression model. The score≥20 target remains post hoc and related to the numeric outcome; both models are in-sample and retrospective. No written approval has been attached.
- [ ] **Final Overleaf synchronization:** The student supplied a previously compiled Overleaf PDF. The report generator now removes outdated “draft” and video placeholders and links the completed postmortem. The revised 13-page report has been compiled in the student's Overleaf account. The GitHub-hosted report remains a separately compiled version from matching source; the actual Overleaf-exported PDF can optionally replace it for byte-identical source provenance.
- [ ] **Email submission:** After checking that links open while signed out, email **this public GitHub repository link** to the professor with the exact subject `BUAN 314 / 370 PROJECT F26`. Verify the professor's email address against the announcement and university directory. Keep the repo public for **at least two weeks after the email is sent**.

**AI-assistant use statement:** AI assisted with exploratory ideas, source checks, scripts, charts, HTML, LaTeX typesetting and presentation preparation. The student directs the research decisions, verifies claims, writes personal academic interpretations and the candid AI postmortem, and reports any instructor-directed presentation change. Important AI pitfalls caught during this work include a majority-class model that identified zero Billboard hits and a source release-date mismatch that could have contaminated artist-history features.
