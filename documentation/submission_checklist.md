# BUAN 314 — final-deliverable status (December 19, 2026)

## Latest professor announcement (reported by student December 18, 2026)

- [x] Oral presentation / self-recorded video **waived**. No video link required for an A grade.
- [ ] Keep the public GitHub repository accessible with all deliverables **for at least two weeks after actual email submission**.
- [x] Student reviewed 15 task ratings and supplied six personal written answers, totaling 600 words. Published in `documentation/postmortem.md` with project evidence links.
- [x] `documentation/prompt_log.md` restructured on December 21 into 19 identifiable project interactions with date/uncertainty, original wording or clearly marked excerpts, response summary, changed-file lists and links to GitHub commits; six earlier summary-only entries, eight returns to previous steps and three reproducible evidence counts. **Not every historical verbatim prompt was recoverable.**
- [x] Required Part 3 `CLAUDE.md` standing rules file added on December 21, clearly marked as a retrospective addition; it was **not** present at initial project setup.
- [ ] Student to personally verify three evidence counts and optionally supply any older exact prompts/date notes from accessible chats to close the remaining historical log gaps.
- [ ] The student supplied the final revised 13-page Overleaf PDF and the GitHub Actions report PDF was rebuilt from matching source. They are not byte-identical, and the exact Overleaf export could optionally replace the GitHub PDF. Check all links in a signed-out browser before emailing.
- [ ] **Email** professor the public repository link; use exact email subject **`BUAN 314 / 370 PROJECT F26`**. Class announcement pasted `slevkoff@sandiego.com` while official University of San Diego profile lists `slevkoff@sandiego.edu`; verify which recipient is intended.
- [ ] Preserve evidence of sent email and public repo availability. Do not switch repository to private until at least fourteen days have elapsed since sending.


## Automated/computational materials prepared and locally verified

- [x] Revised source and reproducible 592,784-song chronology-screened cohort with original source ZIP MD5 validation
- [x] Full codebook, original 24-column source list, missingness/row-accounting, leak-reduction rules, 2010–2018 cohort limits
- [x] Two ordinary OLS targets (Spotify score and exploratory score≥20 indicator), equations, seven slopes each, RMSE, R², accuracy, baseline, confusion, out-of-bounds predictions
- [x] Three scenario predictions from both models, in the LaTeX report and numerical JSON
- [x] A full unsampled correlation screen meeting |r|≈0.20 for the revised targets (+0.451 and +0.394); original Billboard label caveat stated (+0.112)
- [x] 12 EDA subquestions and 12 reproducible numerical CSV summaries. **Authentic student expectations were not preserved before analysis** and cannot be fabricated.
- [x] Eight current report-quality figures in multiple chart forms, including multivariable scatter/box plots and correlation heat map
- [x] 13-page compiled PDF, reusable LaTeX template, 8-PNG Overleaf ZIP
- [x] Self-contained offline HTML, 8 inline SVG figures built from generated model data, 4 filters including two-control explorer, responsive layout
- [x] 21-slide PowerPoint and slide PDF using all 8 report figures, source notes, visual QA with zero out-of-bounds errors
- [x] Presentation cue/timing outline (19:33 including 2-minute interactive demonstration)
- [x] Master script and pinned Python/Node packages, GitHub Actions build recipe, cross-artifact numerical tests
- [x] Original study retained as clearly labeled historical sensitivity, not mixed into revised official outcomes

## Student-only or external-account tasks — genuinely still open

- [ ] **Instructor acceptance / academic decision:** Confirm whether a post hoc threshold of the same Spotify snapshot as the numeric outcome counts as the course's yes/no target. If not accepted, the binary question/data must be redesigned; original Billboard binary also fails 0.20 unsampled source screen.
- [ ] **Student's understanding and academic wording:** Review and revise key interpretations. Do not invent 'what I expected' before seeing data; supply only your authentic documented expectations.
- [x] **Overleaf evidence supplied:** On December 19, 2026, the student supplied the final 13-page Overleaf-compiled PDF from the revised source; the obsolete draft/recording placeholder is gone. GitHub also contains the separately compiled revised report.
- [x] **AI postmortem:** Student-supplied ratings for all 15 tasks, evidenced contributions, and six personal answers (600 words) are committed and linked from the README.
- [x] **Oral presentation and recording waived (student report, December 18, 2026).** Original written rubric required an 18–22-minute camera-on recording; student now reports instructor cancelled this requirement. Keep the slide PDF unless instructor also waived it explicitly.
- [ ] **Final publication:** Confirm the rebuilt report PDF matches the updated LaTeX and recompile in Overleaf, test GitHub/interactive links while signed out, and email the public GitHub URL to the professor with the required subject.

## Honest caution about repo publication

A local complete updated copy or an import ZIP is not proof that GitHub `main`, GitHub Pages or an Overleaf cloud project has been updated. Verify that the *new* `scripts/10_artist_submission.py` and current `report/report.tex` actually appear in your public repository and that the workflow succeeds before claiming final public deployment. The old published site and report may remain live until the new source/generated assets are pushed.

## References

- Original professor directions: `BUAN_314_370_PROJECT_INSTRUCTIONS.html` (Parts 1–13 and rubric)
- Dataset: https://doi.org/10.5281/zenodo.4904639
- Current method: `documentation/artist_submission_method.md`
- Record of original pilot audit: `documentation/artist_vs_song_rubric_audit.md`
