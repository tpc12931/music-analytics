# BUAN 314 — Artist vs. Song audit against original professor directions

**Historical audit only (November 30, 2026):** The “NOT ready” finding below describes the **earlier artist-history pilot before the December 7 revised study**, not the current submitted deliverables. The 13-page report, website, processed data, reproducibility checks, and personal postmortem were subsequently completed. On December 21 the student reported that Professor Levkoff verbally approved the final binary regression model. Consult the [current audit](swarm_audit_2026-12-21.md) rather than treating the old deficiencies below as unresolved.


**Audit date:** November 30, 2026. **Source of requirements:** user-uploaded `BUAN_314_370_PROJECT_INSTRUCTIONS.html`, Parts 1–13 and the grading rubric. **Repository:** https://github.com/tpc12931/music-analytics. This checks the *new artist-history direction*, not just whether the earlier audio-only files exist. Do not read this as an instructor-assigned grade.

## Overall verdict

**NOT ready to submit as the Artist vs. Song project.** The computational pilot and build pass. The old report, slides and interactive HTML still analyze audio-only Billboard and Spotify relationships rather than artist history. The original unsampled correlation screen also does not pass the professor's approximate |r|>=0.20 requirement for the Billboard-hit target.

## Rubric audit

| Category | Weight | Result | Evidence / next action |
|---|---:|---|---|
| Business problem framing | 10% | Partial | Revised descriptive, predictive and prescriptive statements are drafted at `documentation/artist_vs_song_proposal.md`; they are not yet consistently reflected in the README, static report and interactive report. Student must approve final wording. |
| Data viability and provenance | 10% | **Critical: not met without instructor acceptance** | Chronology-screened unsampled cohort: n=592,784; 1,638 hit labels; prior artist-chart weeks correlate with hit status at only r=+0.112. The 5:1 release-year sample gives r~+0.559, but deliberately changes prevalence to 16.67% and does not automatically meet the source viability screen. Academic redistribution license not independently confirmed; source ZIPs properly withheld. |
| Preparation and codebook | 10% | Partial | Original source checksums and samples are documented. The new artist primary-ID extraction, 28-day cutoff, chart-history windows, selection of hits with chart after recorded release, and n changes need a final codebook and wrangling log. `documentation/data_audit.md` still says `Pending verified dataset access` despite subsequent verified access. |
| EDA / prototyped visualizations | 15% | Partial | Pilot has two dedicated figures 09–10; instructions require at least six report-quality charts in four forms with two multivariable views and captions specifying source/n, then the same views in report, slides and HTML. The old eight charts are about the prior problem; they cannot substitute without being integrated into the revised question. `exploration_plan.md` has only five retrospective rows, not the instructed 10–12 precommitted sub-questions with student's 'what I expect' and numeric 'what I found'. |
| Two predictive models | 10% | Partial | Correct form (OLS numeric popularity + OLS binary Hot 100); results have R²/RMSE/confusion/out-of-bounds fields. New final equations, per-slope interpretations in proper units, residual/probability figures, and three realistic predictions from the selected artist-history models are not in the official report. Exploratory alternative OLS fits must be disclosed as sensitivity, not portrayed as validated model selection. |
| Replication and GitHub | 10% | Partial | Latest build run 46539723579 **succeeded** and files 09, 10, and the pilot JSON are present. `run_all.sh` includes pilot. However local script requires manually obtained source ZIPs, README lacks exact version lock, complete input/output/package script inventory and a documented fresh-clone test following README only. |
| Static LaTeX report | 10% | **Fail for new direction** | `report/report.tex` still titled 'Can Audio Characteristics Explain Which Songs Become Billboard Hits?' and contains zero mentions of artist chart history; it includes eight original figures and original model equations. Rebuild around student-approved artist question, with main-body target 10–14 pages, references, source counts and codebook/wrangling/AI appendices. Actual Overleaf-account compile not verified. |
| One-file interactive HTML | 10% | **Fail for new direction** | `docs/index.html` is self-contained and has eight inline SVG views/controls, but no artist-history visualization or new fitted estimates. Rebuild every new report chart with inline HTML/CSS/JS and at least three meaningful interactions, including a two-control chart+metric explorer; verify offline and public deployment. |
| Recorded presentation / slide PDF | 10% | **Fail for new direction** | PPTX and PDF are generated, but the presentation generator contains no artist-history content or figures 09–10. A student-recorded 18–22 minute camera-on presentation, live HTML demo, postmortem closing segment, and public recording link are also absent. |
| AI partnership postmortem | 5% | **Incomplete** | `documentation/postmortem.md` is only a template, not the required student's 15 rated tasks and six answers totaling about 500–800 words. `postmortem_evidence.md` is a useful evidence aid but not the student reflection. |

## Grounded pilot findings

| Cohort | Audio-only popularity R² | Combined popularity R² | Audio-only hit R² | Combined hit R² | Hit recall (audio -> combined) |
|---|---:|---:|---:|---:|---|
| Eligible unsampled, n=592,784 (1,638 hits) | 0.145 | 0.294 | 0.0059 | 0.0165 | 0% -> 0% |
| Release-year matched 5:1, n=9,828 (1,638 hits) | 0.277 | 0.494 | 0.201 | 0.383 | 25.6% -> 60.2% |
| Same-artist matched 5:1, n=7,560 (1,260 hits) | 0.087 | 0.090 | 0.0467 | 0.0469 | 0% -> 0% |

**Do not equate in-sample R² gains with proven future forecasting.** Ordinary R² cannot decrease when predictors are added to the same OLS fit. The same-artist result shows the benefit is mainly across artists and could reflect underlying source-selection differences.

## Source-timing and selection risks

- 7,653 source hit records had a first original chart week **on or before** their stored release date; album/reissue dates can misrepresent the real first release. Excluding these restricts the population and cannot be treated as a random sample.
- Historical artist chart features stop 28 days before release and exclude future Spotify artist snapshots, reducing but not guaranteeing absence of look-ahead bias.
- The publisher's non-hit tracks come from artists who have hits in their catalog, so the original 911,027 records are not all songs ever released.
- The unsampled chronology-screened cohort has only 0.276% hit labels. An always-nonhit classifier therefore already attains ~99.72% accuracy and the combined binary model at a 0.5 cutoff identifies zero hits.
- Statistical significance (e.g. |r|>2/sqrt(n)) does **not** replace the assignment's separate approximate |r|>=0.20 viability requirement.

## Priority order

1. **Resolve data-source viability:** get instructor permission to use the released-year 5:1 case-control sampling for the binary correlation screen, or change the dataset/outcome. Do not conceal failure of the unsampled screen.
2. **Finish a single revised methodology:** select one population and exactly one final numeric and one final binary OLS, keeping audio-only and same-artist results as explicitly labeled checks; get student confirmation of the three revised problem statements.
3. **Rebuild the full descriptive EDA:** add 10–12 traceable subquestions; document genuine pre-analysis expectations if recorded, otherwise acknowledge they were missing; produce six integrated figures with source/n, 4 chart types and 2 multivariate views.
4. **Revise all three final outputs together:** report.tex/PDF, docs/index.html, slides/PDF; use the *same* figures, results and narrative and preserve the 2-control HTML explorer.
5. **Complete replication proof:** new codebook, cleaned log, exact dependency lock, master script with documented data acquisition, fresh clone run/output check. Resolve stale `data_audit.md` and README title/status.
6. **Student-only academic work:** finalize interpretation in own words, produce 15-task/6-answer AI postmortem, compile in own Overleaf account, and record 18–22 minute camera-on talk with live HTML demo. Add a publicly accessible recording link and submit repository URL.

## Evidence pointers

- Official course requirements: user-supplied `BUAN_314_370_PROJECT_INSTRUCTIONS.html`
- Numerical pilot: `outputs/tables/artist_history_pilot_results.json`
- New feature engineering and sampling: `scripts/09_artist_history_pilot.py`
- Revised question: `documentation/artist_vs_song_proposal.md`
- Previously published baseline report: `report/report.tex`
- Previous HTML: `docs/index.html`
- Previous slide generator: `slides/build_slides.js`
- GitHub build: https://github.com/tpc12931/music-analytics/actions/runs/46539723579
