# BUAN 314 final-deliverables audit — December 18, 2026

**December 21 update:** The student has now reported verbally receiving Professor Levkoff's approval of the **current binary regression model**. The incomplete/pending statuses in the dated December 18 audit remain a historical record; see the [current final audit](swarm_audit_2026-12-21.md).


**Historical audit, December 18.** The student subsequently supplied final personal answers and 15 ratings on December 19; the postmortem is now published. The LaTeX report has been updated. See [the current submission checklist](submission_checklist.md) for the latest status.

**Sources:** Original instructor-provided BUAN 314–370 project instructions (Parts 1–13) and the student's 13-page uploaded `BUAN314_Artist_vs_Song_Overleaf.pdf`, combined with current GitHub repository source and project logs. **New instructor guidance (reported by student December 18): oral presentation is no longer required.** This supersedes the original video-delivery instructions for the oral presentation only. Whether an existing slides PDF must still be submitted separately or how the original 10% presentation weight is redistributed remains unknown; do not invent a changed rubric.

## Final deliverables and compliance

| Rubric criterion | Evidence | Status |
|---|---|---|
| Three business problem statements | Current `documentation/proposal.md` revised to the same Artist vs Song numeric and threshold targets as PDF/website | Pass, subject to student wording review |
| Accessible, documented dataset | Official MusicOSet v2 (Zenodo 4904639), publisher MD5 checks, script download | Pass with licensing caveat |
| Approximately 500+ rows, numeric/categorical mix | 592,784 chronology-screened model rows, seven predictors and two numeric/binary outcomes | Pass |
| Absolute correlation about 0.20 for both target variables | Prior artist history: r=+0.451 with later Spotify numeric score and +0.394 with post hoc score>=20 yes/no indicator | **Conditional**: yes numerically; whether a binary threshold of the same target is acceptable to instructor remains unverified |
| Preparation, lineage, codebook | `documentation/wrangling_log.md`, `documentation/codebook.md`, initial 911,027 source records and audit to 592,784 | Present; student should confirm interpretations |
| Exploration and visualizations | 12 documented subquestions and summary CSVs; eight relevant figures, heatmap, multiple chart forms and multivariate views | Mostly met; professor asked for authentic **pre-analysis** expectations and these were not recorded, so do not invent them |
| Both allowed regressions | Two in-sample OLS models, numeric R² 0.294 RMSE 9.91; binary R² 0.217, 89.90% accuracy vs 88.80% baseline, recall 19.84%, out-of-bounds predictions disclosed | Pass with important interpretation cautions |
| Static report in Overleaf | Student uploaded a **13-physical-page PDF** reported as Overleaf export. Includes cover, ~10 numbered main body pages before references, appendices, eight figures, equations and scenarios | Meets format materially. **Uploaded cover still has the obsolete recording placeholder** and "Final Project Draft" label; final Overleaf project must recompile corrected LaTeX and commit that PDF |
| Interactive one-file website | `docs/index.html`, GitHub Pages, generated SVG figures and two-control explorer | Pass based on prior automated/browser audits |
| Replication and version control | Raw source ZIPs not published, numbered scripts, exact dependencies, fresh clone reproducibility, GitHub Actions | Pass based on completed previous build; latest title-page update build should also pass |
| Recorded oral presentation | Original directions: 18–22 minutes with webcam and slides | **Waived per student's report of instructor's latest instruction**; no recording or public video link should be required |
| Slide PDF | Previously required separate slides PDF, present in `slides/` | Keep existing slides unless instructor also waived submission of slides themselves |
| AI postmortem | 15 separate task ratings with real prompt-log incident + student contribution, six **student-authored** answers totaling ~500–800 words | **Not yet complete**. A separate AI-assisted *rough draft* was prepared privately for the student to review, NOT committed as a finished first-person assessment |
| Final submission | Submit **one link**: public GitHub repository URL, everything reachable from top README | Pending student review, final Overleaf PDF/postmortem commit, and professor clarification on threshold outcome |

## Immediate corrections from uploaded Overleaf PDF

- Cover page still reads `Presentation recording: Student recording not yet available`; remove because the oral presentation is reportedly waived. This line has been removed from the *generator template* in GitHub but the student’s downloaded Overleaf project may still contain the older `main.tex`.
- Cover page says `Final Project Draft`, which can be changed to `Final Project` **only after final author review**.
- Appendix C currently states the personal postmortem remains to be written. Add a link/reference to the actual final `documentation/postmortem.md` when the student completes it.
- Note: current binary outcome `Spotify popularity >=20` was selected post hoc from the same Spotify popularity score. This is not an independent measure of commercial success or future forecasting; existing conclusions disclose this correctly.

## Student actions still needed

1. Confirm professor accepts current binary target or make the mandated change if not.
2. Write and personally rate the 15-task postmortem; rewrite/verify six answers in their own words. Do not submit assistant text unchanged as student-authored.
3. Recompile the corrected report in the student’s Overleaf account, inspect the new PDF, then ensure `report/report.pdf` is the final matching version.
4. Submit public repository URL to course portal, following current instructor-specific instructions. Oral recording **not** needed based on the student's reported waiver.

**Project:** https://github.com/tpc12931/music-analytics
