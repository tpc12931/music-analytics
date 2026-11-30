# BUAN 314 — Publication and submission checklist

**Last verified: November 30, 2026.** This checklist distinguishes completed technical work from requirements that the student must personally review or perform.

## Published and verified by assistant

- [x] Public repository: https://github.com/tpc12931/music-analytics
- [x] GitHub Pages interactive report: https://tpc12931.github.io/music-analytics/
- [x] One self-contained HTML file with inline CSS/JavaScript and eight SVG visualizations; no remote scripts or stylesheets
- [x] Original MusicOSet dataset archives checksum-verified; neither original archive is committed to the public repository
- [x] Source/provenance notes, codebook, wrangling log, prompt log, approved A–F decision sheet
- [x] Reproducible 5:1 model sample, with a fixed random seed and full-corpus sensitivity disclosure
- [x] Ordinary least squares popularity model and binary linear probability model; same in-sample model rows
- [x] RMSE, R², coefficient interpretations, linear probability bounds, confusion matrix and majority-class baseline
- [x] Eight static figures spanning multiple figure types and multivariable relationships
- [x] Chart-longevity secondary analysis, clearly distinguished from streaming counts
- [x] LaTeX source and compiled PDF: report/report.tex, report/report.pdf
- [x] 18-slide editable PowerPoint and exported slides PDF
- [x] Single entry-point script: bash run_all.sh
- [x] Automated reproducibility run passed on GitHub Actions, including the improved report layout

## Student-specific academic work still required

- [ ] Read and critically review the report and slides; verify the interpretations reflect your own understanding.
- [ ] Import the separate Overleaf ZIP into your Overleaf account, compile it there, and verify the final appearance.
- [ ] Write your first-person AI-assistant postmortem with concrete moments from the prompt log. Do not submit generic or invented reflections.
- [ ] Record the required 18–22-minute presentation with your camera visible and slides shared. Explain findings in your own words without reading verbatim.
- [ ] Add the final recording link to the README/presentation notes and submit the requested artifacts to the course platform.
- [ ] Confirm deadlines and any department-specific submission instructions from the course.

## Important methodological question for instructor

The full original MusicOSet collection has a Billboard-hit rate of roughly 1.31%; no clearly pre-outcome audio feature reached the course's approximate |r| >= 0.20 correlation screening threshold on that entire population. The student-approved 5:1 sampled analytic dataset does satisfy the screen but artificially raises the hit share. **Ask the instructor whether the documented case-control sampling approach is acceptable** rather than treating this as automatic rubric compliance.

## What the results do not show

- The linear probability model identifies **zero true hits** at the mandatory 0.5 threshold; its accuracy equals the majority-class baseline.
- This is a retrospective, in-sample exercise, not validated release-day forecasting.
- Weekly Billboard chart appearance is not daily streaming volume or a measurement of true virality.
- The sampled hit scores are **not** calibrated probabilities of success among all released songs.

No Sonora source repositories were modified by this project.
