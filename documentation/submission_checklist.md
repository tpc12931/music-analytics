# BUAN 314 — current final-deliverable status (December 7, 2026)

## Latest professor announcement (reported by student December 18, 2026)

- [x] Oral presentation / self-recorded video **waived**. No video link required for an A grade.
- [ ] Keep the public GitHub repository accessible with all deliverables **for at least two weeks after actual email submission**.
- [ ] Complete first-person `documentation/postmortem.md` (15 task ratings with evidence and six answers in the student's own words) before sending.
- [ ] Verify final Overleaf PDF is the corrected version in `report/report.pdf` and all linked artifacts open publicly.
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
- [x] **Overleaf evidence supplied:** On December 18, 2026, student supplied a 13-page PDF represented as compiled from Overleaf. Final corrected version should still be recompiled after removing the title-page recording placeholder and copied to the repository.
- [ ] **AI postmortem:** Supply true 15-task ratings and 500–800 words across the six first-person reflection prompts; do not outsource this personal reflection.
- [x] **Oral presentation and recording waived (student report, December 18, 2026).** Original written rubric required an 18–22-minute camera-on recording; student now reports instructor cancelled this requirement. Keep the slide PDF unless instructor also waived it explicitly.
- [ ] **Final publication:** Commit your completed first-person postmortem, update corrected Overleaf-compiled report PDF, test GitHub/interactive links while signed out, and email the public GitHub URL to the professor with the required subject.

## Honest caution about repo publication

A local complete updated copy or an import ZIP is not proof that GitHub `main`, GitHub Pages or an Overleaf cloud project has been updated. Verify that the *new* `scripts/10_artist_submission.py` and current `report/report.tex` actually appear in your public repository and that the workflow succeeds before claiming final public deployment. The old published site and report may remain live until the new source/generated assets are pushed.

## References

- Original professor directions: `BUAN_314_370_PROJECT_INSTRUCTIONS.html` (Parts 1–13 and rubric)
- Dataset: https://doi.org/10.5281/zenodo.4904639
- Current method: `documentation/artist_submission_method.md`
- Record of original pilot audit: `documentation/artist_vs_song_rubric_audit.md`
