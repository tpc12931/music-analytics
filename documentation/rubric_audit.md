# BUAN 314 rubric audit — 2026-11-30

**Historical audit from November 30, before the final Artist vs. Song design.** These 5:1 sampling and 71,411-row findings were superseded by the 592,784-song analysis. See [current submission checklist](submission_checklist.md) and [December 19 postmortem](postmortem.md).

Compared against the student's uploaded **BUAN_314_370_PROJECT_INSTRUCTIONS.html**, Parts 1–13, final submission checklist and rubric. This audit checks documented evidence, not an instructor-issued grade. Corrected files and successful build runs should be rechecked after every source change.

| Rubric category | Weight | Audit | Evidence / remaining gap |
|---|---:|---|---|
| Problem framing | 10% | Mostly met | Three linked problem statements in documentation/proposal.md; student's own final wording and forecast moment need review. |
| Source/viability | 10% | **Risk / instructor decision** | Original 911,027-row binary outcome has no eligible pre-outcome correlation ≥ ~0.20; approved 5:1 sample raises one correlation to about -0.221 by altering class prevalence. No instructor acceptance recorded. Licensing permission for raw redistribution not confirmed, so raw data properly excluded. |
| Preparation/codebook | 10% | Mostly met; audit details outstanding | Row counts reconcile 911,027 → 71,754 → 71,411; codebook exists. Wrangling log's stale approval statuses corrected 2026-11-30. No complete formal validation-suite report or verified full-dictionary check provided. |
| EDA/figures | 15% | Partial | Eight static figures exist, including heatmap and multiple multivariable plots; exploration plan retroactively documented, but contemporaneous student 'what I expected' notes are missing. Many chart titles describe variables rather than state findings, captions do not always include source and plotted n. |
| Predictive models | 10% | Mostly met | Two OLS models use identical 71,411 rows and report slopes, R², RMSE, 0.5 confusion/baseline, out-of-range fitted scores and scenarios. Binary model classifies zero hits and equals baseline; release-day forecasting claim explicitly disclaimed. Scenario input-range checks need explicit documentation. |
| Replication/version control | 10% | Partial | GitHub Actions build has previously succeeded from original checksummed publisher ZIPs; master run_all.sh exists. README lacks complete script input/output/package/run-order table and exact software/version lock file; a clean local fresh-clone test following only README is not independently documented. |
| Static report | 10% | **Revision required** | Earlier compiled version 9 pages with near-empty last page; professor aims 10–14. Added metadata, executive summary, variable table, slope explanations, references, codebook and wrangling appendices. Revised PDF awaits successful final action verification. No student-written interpretations or Overleaf-account compile confirmed. Figure references and number audit need independent verification. |
| Interactive report | 10% | Mostly met | docs/index.html includes eight inline SVG views, two dropdowns, slider and two checkbox controls, without external JS/CSS. GitHub Pages is live. Needs full browser interaction/responsiveness check and data/number/color consistency check against static figures; SVG display uses 1,500-item sample in some places. |
| Presentation | 10% | Partial | PowerPoint and PDF available. Earlier generator included 7 of 8 report plots; residual plot added in code and new build pending. Narrated 18–22 min video with camera, live HTML demo and personal postmortem discussion not recorded. |
| AI-assistant postmortem | 5% | **Incomplete** | documentation/postmortem.md is explicitly a prompt template; professor requires 15 ratings with logged evidence plus six student-authored answers totalling about 500–800 words. A factual evidence inventory is available in documentation/postmortem_evidence.md. |

## Priority order

1. **Instructor / methodological approval:** Verify that the professor accepts case-control-like 5:1 non-hit sampling as a legitimate way to meet the correlation viability screen. Otherwise revise dataset/outcome or get written approval; do not misrepresent naturally occurring hit prevalence or model prediction skill.
2. **Verify rebuilt artifacts:** Check the latest Actions run succeeded, report PDF opens and includes appendices, all eight graphs appear in the presentation, and the Pages link works.
3. **Complete reproducibility documentation:** README script table (filename/input/output/library/order), versions file with exact tested Python and package versions, test results, clean fresh-clone reproduction instructions. Verify publisher license statement.
4. **Finish descriptive documentation:** Add source and plotted n to each figure/caption; retain honest note that student's pre-analysis expectations were not recorded. Have student supply actual expectations where possible.
5. **Academic report quality:** Include a numbered source list, cross-references and student-written interpretations; compile in the student's Overleaf account and check formatting/wording. Maintain accurate caveats about late popularity snapshots and sampling.
6. **Presentation and postmortem:** Student writes and validates the 15-task ratings and six reflective answers, then personally records the 18–22-minute presentation with camera on and a short live HTML demo; add accessible video link and submit.

## What should not be claimed

- The 83.25% hit model accuracy is NOT predictive success: 83.25% equals the non-hit majority baseline; zero hits are identified.
- The 5:1 sampled model scores are NOT calibrated hit probabilities for the original population (1.31% hits).
- The original weekly Billboard chart archive is NOT daily Spotify streaming data.
- A successful GitHub Action is NOT equivalent to a proven Overleaf-account compile, student interpretation, or recorded presentation.

## Verification links

- Repository: https://github.com/tpc12931/music-analytics
- Interactive report: https://tpc12931.github.io/music-analytics/
- Published model table: outputs/tables/provisional_model_results.json
- Data decision sheet: documentation/decision_sheet.md
- Course postmortem evidence inventory: documentation/postmortem_evidence.md
