# BUAN 314 / 370 — multi-pass final submission audit

**Audit performed December 21, 2026 (Pacific).** Scope: original instructor-provided Parts 0–13 and the later instructor message waiving the presentation recording; public GitHub repository `tpc12931/music-analytics`; the student-supplied 13-page *Final Project* Overleaf PDF; generated numerical JSON; offline reproducibility verifier; and independent desktop/mobile HTML interactions.

**Summary:** The necessary **technical artifacts exist and cross-check**, the student-written postmortem is committed and the repository is public. A technical pass is **not** proof of full academic compliance, A-level quality, or submission. Several **student/instructor-dependent gates remain open**. The issues are stated directly rather than masked by checkmarks.

## Independent audit streams and outcomes

| Audit stream | Checked evidence / observed result | Status |
|---|---|---|
| Repository structure/public access | Public `main`; README, project rules, `data` retrieval, numbered scripts, `documentation/`, `report/`, `slides/`, `docs/`, `outputs/` and workflow are present. Largest committed file approximately **1.1 MB**; publisher archives and credentials not published. | **PASS** |
| Link integrity | All current README and postmortem local links resolved to public repository paths at audit. Prompt-log and evidence-inventory relative references resolved as well. | **PASS** |
| Research framing | Same artist-vs-song decision-maker and three linked descriptive, retrospective predictive and proposed prescriptive statements in README, proposal and report. Editorial optimization is clearly an **unimplemented proposal**. | **PASS with interpretive caveat** |
| Dataset viability | MusicOSet expanded archive **911,027** song records; chronology-eligible **596,390**, incomplete **3,606** removed, and **592,784** analyzed. At least three numeric and two categorical variables; source checksums, codebook and row accounting documented. | **PASS** |
| Independent source verification | Official MusicOSet v2 Zenodo DOI and publisher MD5 for `additional.zip` / `musicoset_popularity.zip` match project records. Publisher data are open to download, **specific raw-file redistribution license not independently confirmed**. Withholding the ZIPs and supplying checksum-verified retrieval is appropriate. | **PASS for provenance; rights caution** |
| Exploration/expectations | Twelve exploratory subquestions, numerical CSVs and findings, correlation table and heatmap. All original *pre-analysis* expectations are marked **not recorded**. | **PARTIAL** — real missing contemporaneous evidence |
| Visualization requirements | Eight current PNGs, at least four chart forms, multivariate figures, chart/source labels and LaTeX/slides/HTML correspondence. New [Part 7 interaction plan](interactive_plan.md) explicitly maps each view to its data and explains interactivity. | **PASS for delivered figures; original planning chronology not established** |
| Modeling method | Same **592,784** rows and seven predictors for numerical and binary ordinary OLS. Equations, fitted coefficients, RMSE, R², 0.5 confusion matrix, majority baseline, 14.90% out-of-bounds LPM values and three scenarios all present. No future validation claim. | **PASS technically** |
| Modeling outcome acceptability | Numeric target is later Spotify popularity (0–100). Binary target is **the same Spotify score thresholded at ≥20**, chosen after exploring outcomes; numerically r≈0.451 and r≈0.394 pass the approx 0.20 screen. The earlier Billboard label remains too weak at r≈0.112 in the unsampled cohort. | **APPROVAL REPORTED** — student says professor verbally approved the current binary model; numerical limitations remain |
| Predictor expected signs before fitting | The course says student should record expected directions before model fitting. No genuine dated predictor-sign notes from before fitting were recovered. | **PARTIAL** — cannot reconstruct after the fact |
| Static PDF | Student-supplied **13-page** Overleaf export displays *Final Project*, Dec 19, eight numbered figures, model equations, scenarios, references, codebook/wrangling and AI-use appendices; no stale video placeholder. All 13 pages rendered as a contact sheet and visually inspected, with selected pages examined individually. | **PASS** |
| Report numeric consistency | [Source-key number audit](report_number_audit.md) ties 26 substantive claims, eight coefficients per model and all three scenarios to generated JSON; no mismatch found in those checks. The course's stronger literally-*every-number* audit has not been independently proven complete. | **PASS for reviewed claims; minor audit-scope gap** |
| GitHub PDF provenance | Public `report/report.pdf` is the successful automated LaTeX compile of corrected source (about **783 KB**); the final student Overleaf PDF is a separate compile (about **830 KB**). They are not claimed byte-identical. | **MINOR ORIGIN DIFFERENCE** — optional exact student export upload |
| Interactive HTML implementation | Current GitHub HTML source contains eight figure chart containers, a separate explorer, native SVG draw functions, inline styling/data/JS and no external JS/CSS. | **PASS** |
| Independent interactive/browser QA | Source-derived local report in Chromium: **9 SVGs**, **4 dropdown controls**, all four redraw the intended chart, hover tooltips on **all eight figures and explorer**, no JS errors and no horizontal overflow at **1400px and 390px**. | **PASS locally** |
| Public Pages | GitHub Pages deployments have completed successfully; an independent signed-out live-browser fetch of the Pages URL was **not completed** in this audit. | **PASS deployment, live access check still recommended** |
| Reproduction and source security | Independently ran `scripts/15_verify_submission.py` on extracted complete-project package: **PASS** — n=592,784, 2 models, 8 figures, 12 EDA tables, 13 report pages, 21 presentation slides, 8 HTML views, no committed raw publisher ZIP. Separate local source scan found no obvious AWS/GitHub key or private-key patterns. The source-code artifact GitHub Actions previously completed successfully. | **PASS** |
| AI prompt log | 20 identifiable interactions with original wording/excerpts, six older summaries, eight loops, documented file changes/commits and three count checks in [prompt log](prompt_log.md). `CLAUDE.md` exists now but **was added retrospectively**. Earlier verbatim prompts/dates remain partly missing. | **PARTIAL historic evidence** |
| AI postmortem | Student-supplied 15 mixed task ratings, evidence links and contributions, six first-person responses totaling **600 words**; all rows now point to direct [prompt-log moments](prompt_log.md). | **PASS** |
| Student check of three AI evidence counts | Three source-backed counts are listed and attributed. The student's required **personal** verification of the counts is not independently recorded. | **STUDENT ACTION** |
| Presentation/slide PDF | Slide PDF and editable PowerPoint present. Professor explicitly **waived camera-on recorded presentation** and public recording link, even for an A. The waiver does not say to delete slides. | **PASS** |
| Final submission and retention | Professor requested **one emailed public GitHub URL**, subject **`BUAN 314 / 370 PROJECT F26`**, public for **two weeks after submission**. Connected sent-mail search found no matching email; another account could have been used. | **NOT VERIFIED AS SENT** |

## Independent numerical checks

- `n = 592,784`, `popular20 = 66,399`, ratio **11.20%**.
- Numeric OLS **R²=0.2936205**, audio-only **R²≈0.1450**, RMSE **≈9.911** Spotify-score points.
- Binary LPM **R²=0.2170602**, accuracy **89.90%** vs **88.80%** majority baseline, positive recall **19.84%**.
- Confusion: TN **519,754**, FP **6,631**, FN **53,226**, TP **13,173**, summing to 592,784. **88,322** fitted linear probabilities below zero and **zero** above one.
- Artist-history Pearson r **+0.451** with numeric Spotify popularity, **+0.394** with derived binary indicator, **+0.112** with the original Billboard-hit diagnostic.
- Three scenario outputs, predictor coefficients and group rates have exact source keys in [report number audit](report_number_audit.md).
- Important research limit: models are **retrospective, in-sample, noncausal**; improving a nested model's fitted R² is expected mathematically when adding predictors.

## Open gates: what can and cannot be fixed honestly

1. **Instructor approval (student report; resolved for planning).** On December 21 the student said Professor Levkoff verbally approved the current binary regression approach. No independent written confirmation is available, so report this as the student's account, not as a documented faculty endorsement. The score≥20 indicator remains post hoc and is **not an independent event**, as the report already discloses.
2. **Student-authentic time-order evidence (important).** Find any genuine pre-analysis expectations and predictor-sign predictions in dated earlier notes. If missing, keep the honest disclosures. New predictions for genuinely **new** analyses can be recorded before testing, but must not be inserted retroactively as expectations for the 12 completed analyses.
3. **Student authorship of interpretations and expected slope signs (important).** The instructor says the student should write the report's interpretations and record expected predictor directions **before** model fitting. We can audit equations and language but cannot establish that every explanatory sentence reflects the student's own independently reviewed words or that expected signs were recorded in advance. The student should read the finished report, replace any explanations that do not represent their own interpretation, and avoid backdating expectations.
4. **Historical AI prompt completeness (moderate).** The current ledger captures traceable available exchanges but cannot recreate all early verbatim text. Do not invent past chats. Student can personally open older project conversations and add any exact prompts/dates; verify the three specified counts.
5. **Overleaf binary provenance (minor).** The final Overleaf PDF exists and is visually correct. Optionally put the **exact** exported file at `report/report.pdf`; the present GitHub file is a separate compile of matching revised LaTeX. Re-running artifact CI could replace a manually uploaded PDF.
6. **Part 10 Overleaf source workflow (satisfied using an allowed option).** The original directions explicitly allow a direct Overleaf ZIP import. GitHub synchronization, with a second report-only repository, is described as an **optional route for eligible paid/institutional subscriptions**, not a required second public repository. The student used the ZIP route and supplied an Overleaf-compiled PDF; no new repository is needed.
7. **Source-license precision (minor).** Data are openly published and fetched from the original DOI; no unambiguous raw publisher-archive redistribution grant was identified. Raw files are deliberately omitted. Do not repost them without checking rights.
8. **Submission email (required, outside automated project build).** Verify the actual recipient: the pasted announcement used `slevkoff@sandiego.com`, while the [official USD faculty profile](https://www.sandiego.edu/business/about/biography.php?profile_id=4170) lists **`slevkoff@sandiego.edu`**. Then email only the public repo URL with the exact required subject. Keep the repo public for 14 days after sending.

## Submission checklist for student

- [x] Student reported verbal approval from Professor Levkoff for the binary regression model. Preserve the honest disclosure that the two target definitions are mechanically related.
- [ ] Add any actually contemporaneous exploratory expectations/expected slope signs, if they exist; otherwise leave them accurately marked missing.
- [ ] Independently check three [AI evidence counts](postmortem_evidence.md) and current [prompt log](prompt_log.md).
- [ ] Read the report's findings, model slope interpretations and recommendation; revise any interpretation that does not reflect your own understanding or words.
- [ ] Optionally replace the public PDF with the exact student Overleaf export.
- [ ] Open [repository](https://github.com/tpc12931/music-analytics) and [interactive report](https://tpc12931.github.io/music-analytics/) while signed out.
- [ ] **Email** repository link with subject `BUAN 314 / 370 PROJECT F26` to verified professor address.
- [ ] Keep repository public for at least two weeks after email submission.

**Overall conclusion:** **Substantially complete, technically tested, and suitable for final student review. Not an unconditional “all rubric requirements satisfied” finding.** The remaining substantive problems depend on actual student evidence or instructor approval; neither can be generated honestly by code.


## Addendum — December 21 processed-data/codebook repair

A more literal reading of the instructor's **Part 5** revealed that the earlier implementation performed cleaning inside a DataFrame but did not save its row-level processed table under `data/processed/` or validate its complete-schema ranges separately. This gap has now been **fixed in source code**:

- `scripts/10_artist_submission.py` exports `data/processed/song_model_2010_2018.csv.gz` with exactly **592,784 songs and 15 model/ID fields** from the existing complete-case analysis.
- `scripts/16_validate_processed.py` checks uniqueness, all required cells, category/range constraints, the documented release-date window, reconstructed artist-history flags, the binary threshold, Pearson correlations, and source row accounting.
- `run_all.sh` executes the new validator automatically; `scripts/15_verify_submission.py` checks the processed export exists.
- The [codebook](codebook.md) now includes one detailed row for **each of the 15 processed fields**, including computed actual observed range, missing share, raw source and transformation.
- The `data/raw/` and `data/processed/` directories are visible in GitHub via explanatory README files, while their actual source/derived data remain ignored for rights/privacy reasons.
- Independent local execution **passed** on the original checksum-matched MusicOSet archives. Generated CSV.GZ size approximately **17.4 MB**. **GitHub Actions run [50946563118](https://github.com/tpc12931/music-analytics/actions/runs/50946563118) completed successfully** on December 21 Pacific (December 22 UTC): publisher archives were downloaded and verified, the 592,784-row processed file was regenerated, the new validator passed, the eight figures/HTML/Overleaf ZIP/report/slides were rebuilt, and the cross-artifact checker succeeded. Generated public artifacts were committed back to `main`.

These repairs improve Part 5 compliance. The instructor-approval issue was subsequently addressed through the student's reported verbal conversation; genuinely missing pre-analysis predictions, historical verbatim prompt gaps, student-written interpretation review, and final submission email remain separate.
