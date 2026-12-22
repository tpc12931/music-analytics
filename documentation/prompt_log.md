# AI Assistant Prompt Log — verified excerpts and transparent historical reconstruction

**Project:** BUAN 314 / 370, *Does the Artist Matter More Than the Song?*  
**Last reconciled:** December 21, 2026  
**Evidence base:** Visible project conversation, the original first eight-stage prompt log, instructor-provided project directions, and the public GitHub commit history. This is **not** a complete exported transcript of every ChatGPT conversation.

## How to read this record

Professor Levkoff's Part 3 specifies one entry **after every project prompt**, with the **date**, the **prompt as written**, a **one-sentence summary of what AI did**, and **files changed**. Part 2 additionally requires each return to an earlier step to record *what was tried, why it failed, and what changed*. Part 13 requires the student to check three evidence counts and rate all 15 assistant tasks personally.

**Evidence labels:** *Verbatim* means text visible in the project conversation; *excerpt* identifies a short quotation from a longer supplied message, not a complete transcript; *summary only* means exact original wording was not recovered; *attachment* means there was no user-written prompt. A date range or “not recovered” is intentional. A GitHub commit date **proves when a file changed, not exactly when a user typed the associated prompt**. No entries have been filled in with guessed exact prompt text or invented times.

**Privacy and scope:** The course does not require unrelated ChatGPT history, passwords, personal conversations, or the raw publisher data. Long student-written reflection drafts are represented in [the final postmortem](postmortem.md); the complete originals remain in the student's conversation rather than being duplicated here. The prompt ledger is a retrospective best-effort reconstruction because this per-prompt logging rule was not implemented from the start.

## A. Recovered user prompts and subsequent work

The following `21` entries are individually identifiable project interactions. They should not be mistaken for an exhaustive count of every historical project message.

<a id="p01"></a>

### P01 — 2026-11-30 · Part(s) 1, 2, 8

**Original prompt / preserved excerpt:**

> ok lets do number 1 then

**Record quality:** Verbatim short message quoted in the course project record. Documented artist-history pivot; exact message timestamp is not retained.

**AI response (one sentence):** Compared artist-chart history with musical features, screened suspect stored release dates, and started the Artist vs Song pilot.

**Files changed:** `scripts/09_artist_history_pilot.py`, `documentation/artist_vs_song_pilot.md`, `documentation/artist_vs_song_proposal.md`

**Independent record:** [pilot script](https://github.com/tpc12931/music-analytics/commit/f05831357); [revised proposal](https://github.com/tpc12931/music-analytics/commit/5f3c69758)

**Return/correction:** Returned from the weak Billboard-hit approach to a revised research question.

<a id="p02"></a>

### P02 — 2026-12-07 · Part(s) 5–12

**Original prompt / preserved excerpt:**

> finish all finding and in progress activites. Do not stop unless you have questions or need permissions

**Record quality:** Verbatim short message preserved in conversation. Dated project completion request (Pacific date); exact minute not preserved.

**AI response (one sentence):** Built the revised 592,784-row analysis, eight figures, 12 EDA tables, OLS report, interactive HTML, slide PDF and reproducibility checks.

**Files changed:** `scripts/10_artist_submission.py` through `15_verify_submission.py`, `docs/index.html`, `report/report.tex`, `report/report.pdf`, `outputs/figures/11_...`–`18_...`, `outputs/tables/eda/`, `slides/` and supporting documentation

**Independent record:** [analysis/source files](https://github.com/tpc12931/music-analytics/commit/92143bae2); [generated artifacts](https://github.com/tpc12931/music-analytics/commit/770d28d82)

**Return/correction:** Reworked the original Billboard outcome into a retrospective Spotify numeric and selected-threshold binary study. The instructor has not approved that choice on record.

<a id="p03"></a>

### P03 — 2026-12-18 · Part(s) 10, 12, 13

**Original prompt / preserved excerpt:**

> Here is the over leaf.
> Make a rough draft of the ai reflection
> 
> Recheck requirments. Teacher said we no longer need to present it

**Record quality:** Verbatim short message preserved in conversation. Overleaf/reflection review session; day grounded in dated project audit.

**AI response (one sentence):** Checked the provided 13-page Overleaf PDF against the rubric, prepared a reflection worksheet/draft, and flagged a stale presentation-recording placeholder.

**Files changed:** `documentation/submission_checklist.md`, `README.md`, `report/artist_report_template.tex` (subsequent correction commits)

**Independent record:** [December 18 audit](2026-12-18_final_audit.md)

**Return/correction:** Returned to the LaTeX title page after the instructor changed the presentation requirement.

<a id="p04"></a>

### P04 — 2026-12-18 · Part(s) 12, final submission

**Original prompt / preserved excerpt:**

> Hi All,  I've decided you're all off the hook to self-record your presentation, so please don't worry about including that link in the deliverables.  If you'd still like to, I'll certainly take a look (not required for an A grade).

**Record quality:** Verbatim opening paragraph of the professor's announcement; the full announcement supplied in chat also required a two-week public repository, email submission and exact subject. Student-supplied announcement, recorded in project README on December 18.

**AI response (one sentence):** Removed recording from the remaining deliverables; documented email submission with exact subject and two-week public GitHub retention.

**Files changed:** `README.md`, `documentation/submission_checklist.md`, `documentation/publication_instructions.md`

**Independent record:** [submission guidance](https://github.com/tpc12931/music-analytics/commit/ba51f3f44); [README revision](https://github.com/tpc12931/music-analytics/commit/21e434a89)

**Return/correction:** Changed the submission path from a video/portal assumption to one repository link emailed to the professor.

<a id="p05"></a>

### P05 — 2026-12-18–19 · Part(s) 0–13

**Original prompt / preserved excerpt:**

> name every item that had to be completed in order to be completed

**Record quality:** Verbatim message preserved in conversation. Day of this individual message not independently recovered; it occurred in the reflection/submission-review session.

**AI response (one sentence):** Listed the original assignment requirements and compared completed deliverables with remaining work.

**Files changed:** None; informational answer only.

**Independent record:** [Submission checklist](submission_checklist.md)

**Return/correction:** Triggered another requirements comparison.

<a id="p06"></a>

### P06 — 2026-12-18–19 · Part(s) 13

**Original prompt / preserved excerpt:**

> give the the outline of the personal ai reflection. (do i need to show all my chatgpt chats?)

**Record quality:** Verbatim message preserved in conversation. Reflection review session; individual message timestamp unavailable.

**AI response (one sentence):** Explained 15 task ratings, six answers, supporting evidence and the difference between a prompt log and publishing all chat transcripts.

**Files changed:** None; informational answer only.

**Independent record:** [Final postmortem](postmortem.md)

<a id="p07"></a>

### P07 — 2026-12-18–19 · Part(s) 13

**Original prompt / preserved excerpt:**

> ok give me all the details i need to know in order to do this assigment, and make a rough draft of it completed

**Record quality:** Verbatim short message preserved in conversation. Reflection review session; individual message timestamp unavailable.

**AI response (one sentence):** Provided an evidence-grounded example of a 15-task table and six sample answers, clearly identifying the draft as AI-authored pending student's personal review.

**Files changed:** None in this interaction; draft shown in the conversation.

**Independent record:** [Evidence inventory](postmortem_evidence.md)

<a id="p08"></a>

### P08 — 2026-12-18 · Part(s) 13

**Original prompt / preserved excerpt:**

> Ok now that you have a rough draft complete it

**Record quality:** Verbatim short message preserved in conversation. GitHub's initial student-review draft commit is December 18 Pacific (December 19 UTC); message timestamp unavailable.

**AI response (one sentence):** Prepared a full draft in the repository with 15 proposed ratings, task evidence and six example answers, explicitly labeled for student review.

**Files changed:** `documentation/postmortem.md`

**Independent record:** [AI review draft](https://github.com/tpc12931/music-analytics/commit/475460d73)

**Return/correction:** Assistant draft was subsequently replaced with the student's own judgments and answers.

<a id="p09"></a>

### P09 — 2026-12-18–19 · Part(s) 13

**Original prompt / preserved excerpt:**

> is this good now?

**Record quality:** Verbatim closing question only; the same message included the student's full 15-row ratings/evidence/contribution table. Its final reviewed content is preserved in `postmortem.md`, not reproduced word-for-word in this log. Student submitted a long Part 1 rating table during the reflection-review session; exact message timestamp unavailable.

**AI response (one sentence):** Checked all 15 task ratings and evidence links; identified minor accuracy differences involving the 5:1 sample, approval wording and the earlier eighth-figure correction.

**Files changed:** None in this interaction; reviewed in chat.

**Independent record:** [Student-written task table](postmortem.md)

**Return/correction:** Requested precision corrections before publication.

<a id="p10"></a>

### P10 — 2026-12-18–19 · Part(s) 13

**Original prompt / preserved excerpt:**

> here is part 2

**Record quality:** Verbatim leading request only; it accompanied the student's full first version of six personal reflection answers in the chat. The full message is not duplicated in the public repository. First personal six-answer draft appeared before the dated December 19 revision.

**AI response (one sentence):** Checked the six answers and found they were about 379 words, below the 500–800-word requirement; suggested specific expansions without changing the student's voice.

**Files changed:** None; review only.

**Independent record:** [Final student postmortem](postmortem.md)

**Return/correction:** Revised the incomplete-length reflection.

<a id="p11"></a>

### P11 — 2026-12-19 · Part(s) 13

**Original prompt / preserved excerpt:**

> ### 1. Where was the assistant the strongest partner, and why?

**Record quality:** Verbatim heading excerpt; the message contained the student's expanded six answers, subsequently incorporated into `postmortem.md`. Later completed student reflection provided during the December 19 review session.

**AI response (one sentence):** Verified all six questions, the three-sentence final answer and a word count within the 500–800-word range; flagged two possible accuracy/consistency improvements.

**Files changed:** None in this interaction; review only.

**Independent record:** [Final student postmortem](postmortem.md)

**Return/correction:** Corrected the earlier word-count shortfall.

<a id="p12"></a>

### P12 — 2026-12-19 · Part(s) 10, 13

**Original prompt / preserved excerpt:**

> Ok update everything and correct where you see fit.

**Record quality:** Verbatim short message preserved in conversation. Date corroborated by immediately following GitHub commits.

**AI response (one sentence):** Committed the student's reviewed 15 ratings and six answers (600 words), updated the README and checklist, removed the report's obsolete 'Draft' and video text, and rebuilt the compiled artifacts.

**Files changed:** `documentation/postmortem.md`, `README.md`, `documentation/submission_checklist.md`, `report/report.tex`, `report/artist_report_template.tex`, generated `report/report.pdf` and Overleaf ZIP

**Independent record:** [student postmortem](https://github.com/tpc12931/music-analytics/commit/dcc93926a); [final LaTeX](https://github.com/tpc12931/music-analytics/commit/974bae81d); [regenerated PDFs](https://github.com/tpc12931/music-analytics/commit/05f29c456)

**Return/correction:** Reconciled inconsistent report, postmortem and submission status.

<a id="p13"></a>

### P13 — 2026-12-19–21 · Part(s) 10, final submission

**Original prompt / preserved excerpt:**

> how can i do the overleaf update? what do i need to submit

**Record quality:** Verbatim message preserved in conversation. Conversation date not individually recoverable.

**AI response (one sentence):** Explained how to import the Overleaf project ZIP, recompile the final LaTeX PDF and submit the public GitHub link by email.

**Files changed:** None; user guidance only.

**Independent record:** [Published Overleaf ZIP](../report/BUAN314_Artist_vs_Song_Overleaf.zip)

<a id="p14"></a>

### P14 — 2026-12-19–21 · Part(s) 10

**Original prompt / preserved excerpt:**

> [No text prompt; user uploaded `BUAN314_Artist_vs_Song_Final_Overleaf.pdf`]

**Record quality:** Attachment-only interaction, not a fabricated verbal prompt. An attachment-only message followed the Overleaf instructions; exact upload date not independently established.

**AI response (one sentence):** Verified the submitted Overleaf export was 13 pages, titled Final Project, and no longer included the recording placeholder.

**Files changed:** None directly from the upload; the GitHub repository still holds its separately compiled corrected report.

**Independent record:** [Report source](../report/report.tex); [GitHub compiled PDF](../report/report.pdf)

**Return/correction:** Verified the report revision.

<a id="p15"></a>

### P15 — 2026-12-19–21 · Part(s) 10, final submission

**Original prompt / preserved excerpt:**

> Can you upload this file

**Record quality:** Verbatim message preserved in conversation. Conversation date not individually recoverable.

**AI response (one sentence):** Checked GitHub upload capabilities and confirmed a corrected PDF already existed, but did not replace it byte-for-byte with the attached Overleaf PDF.

**Files changed:** None.

**Independent record:** [Published report PDF](../report/report.pdf)

**Return/correction:** Exact Overleaf-export origin remains a minor technical difference.

<a id="p16"></a>

### P16 — 2026-12-19 · Part(s) 0–13

**Original prompt / preserved excerpt:**

> Do a final audit of everything. Make sure everything is complete and sufficient

**Record quality:** Verbatim message preserved in conversation. Final audit files were committed December 19; user's exact message timestamp is not retained.

**AI response (one sentence):** Rechecked public repo contents, all README/postmortem relative links, 13-page PDF, Pages deployment, source checksums, analyses, and sent-email evidence; published a detailed audit.

**Files changed:** `documentation/final_submission_audit_2026-12-19.md`, `documentation/prompt_log.md`, `README.md`, `documentation/postmortem_evidence.md`

**Independent record:** [final audit](https://github.com/tpc12931/music-analytics/commit/91a5b973f); [prompt-log coverage](https://github.com/tpc12931/music-analytics/commit/711fb9b92); [README audit link](https://github.com/tpc12931/music-analytics/commit/b67b7236b)

**Return/correction:** Found two unresolved academic risks: related binary outcome and absent contemporaneous EDA expectations.

<a id="p17"></a>

### P17 — 2026-12-19–21 · Part(s) 2, 6, 10, 13, final submission

**Original prompt / preserved excerpt:**

> what are the issues and how can we solve it?

**Record quality:** Verbatim message preserved in conversation. Issue-review message followed the final audit; individual timestamp not available.

**AI response (one sentence):** Ranked unresolved issues, recommended instructor confirmation of the binary target and genuine prospective expectations for any new EDA, and distinguished mandatory submission from optional improvements.

**Files changed:** None; advice only.

**Independent record:** [Final audit](final_submission_audit_2026-12-19.md)

**Return/correction:** Returned to method acceptability and the exploration-plan evidence gap.

<a id="p18"></a>

### P18 — 2026-12-21 · Part(s) 3, 13

**Original prompt / preserved excerpt:**

> what are the insturction about the submission prompt log component

**Record quality:** Verbatim message preserved in conversation. Current project discussion date; individual minute unavailable.

**AI response (one sentence):** Read the original course instructions and identified the per-prompt date, exact prompt, one-line AI action and changed-files requirements, plus the rule to log failures/loops.

**Files changed:** None; requirements explanation only.

**Independent record:** [Original assignment paraphrase / reference](submission_checklist.md)

**Return/correction:** Reopened Part 3 after finding the existing log recorded only broad stages.

<a id="p19"></a>

### P19 — 2026-12-21 · Part(s) 3, 13

**Original prompt / preserved excerpt:**

> ok create everything that needs to be done

**Record quality:** Verbatim current request. Current user request in this conversation.

**AI response (one sentence):** Retrospectively rebuilt a dated per-prompt ledger with direct quotations and explicit historical gaps, added CLAUDE.md project rules, checked three evidence counts, and updated links/checklists. Exact missing past prompts were not invented.

**Files changed:** `CLAUDE.md`, `documentation/prompt_log.md`, `documentation/postmortem_evidence.md`, `README.md`, `documentation/submission_checklist.md`

**Independent record:** [Current prompt log](prompt_log.md); [evidence inventory](postmortem_evidence.md)

**Return/correction:** Closed the documentation gap where possible; cannot recover complete verbatim transcripts that were never captured.

<a id="p20"></a>

### P20 — 2026-12-21 · Parts 0–13 and final submission

**Original user prompt (verbatim):**

> ok now swarm audit everything, so the project has everything that was needed

**AI response (one sentence):** Independently rechecked the full course rubric, source and numeric outputs, student final Overleaf PDF, local reproduction verifier, desktop/mobile HTML interactions and GitHub publication, then added the exact Part 7 interactive plan, quantitative source ledger and comprehensive audit with clear remaining student/instructor gates.

**Files created or changed:** `documentation/interactive_plan.md`, `documentation/figure_html_interaction_plan.md`, `documentation/report_number_audit.md`, `documentation/swarm_audit_2026-12-21.md`, `documentation/exploration_plan.md`, `documentation/postmortem.md` (evidence references only), `documentation/submission_checklist.md`, `documentation/codebook.md`, `documentation/wrangling_log.md`, `README.md`, `.gitignore`, `run_all.sh`, `scripts/10_artist_submission.py`, `scripts/15_verify_submission.py`, new `scripts/16_validate_processed.py`, `data/raw/README.md`, `data/processed/README.md`, and this prompt log. Local browser/PDF test files were created only for audit, not committed as new project deliverables.

**Independent record:** [Part 7 interactive plan](interactive_plan.md), [source-number audit](report_number_audit.md), [full rubric audit](swarm_audit_2026-12-21.md).

**Return/correction:** Added the course-requested `interactive_plan.md`, documented numeric-source evidence, and closed the previously overlooked Part 5 gap by exporting a 15-column processed file and validating it in the master pipeline. The local rebuild and new validator passed; no pre-analysis expectations or independent instructor approval were fabricated.

<a id="p21"></a>

### P21 — 2026-12-21 · Instructor approval and final presentation review

**Original user prompt (verbatim):**

> I talked to the professor about the binary regression model and got the ok.
>
> is everything else fine? is there anything in this submission that could make me look bad?

**Record quality:** Verbatim user message, current December 21 project discussion. The student's report of a verbal conversation is not a professor email or independently documented faculty approval.

**AI response (one sentence):** Rechecked public report, README, postmortem, dated audits and model caveats for grading or credibility risks, updated current files to reflect student-reported verbal approval, marked old rubric audits as superseded, and preserved outstanding pre-analysis, authorship and submission issues.

**Files changed:** `README.md`, `documentation/submission_checklist.md`, `documentation/swarm_audit_2026-12-21.md`, `documentation/proposal.md`, `documentation/publication_instructions.md`, `documentation/instructor_review_note.md`, `documentation/artist_vs_song_rubric_audit.md`, `documentation/final_submission_audit_2026-12-19.md`, `documentation/dataset_viability.md` (also corrected original publisher name), `documentation/approval_record.md`, `documentation/2026-12-18_final_audit.md`, and this prompt log. No model, dataset, figures, or PDF analytical content was changed.

**Return/correction:** Current documents previously stated the professor's approval was not verified. The student has now reported verbal approval; the result is attributed accurately without representing an email or official written decision.

## B. Earlier work whose exact prompt text cannot be recovered

This section preserves known work rather than silently inventing the mandatory verbatim prompt field. Where an original chat can be opened, add that *actual* prompt and date; otherwise leave the uncertainty visible.

| Entry | Date of available evidence | Recorded interaction | Original prompt as written | One-sentence AI response | Files changed / evidence | Assignment parts |
|---|---|---|---|---|---|---|
| H01 | Not recovered | Original music engagement / chart-success question and source exploration | **Exact original user text not preserved** | AI compared song virality, chart-entry labels and original versus expanded MusicOSet dataset. | &#96;documentation/dataset_viability.md&#96;, &#96;documentation/expanded_dataset_validation.md&#96;, &#96;documentation/data_provenance.md&#96; | Parts 1–2, 4 |
| H02 | Not recovered | Original MusicOSet data ZIP supply after automated retrieval failed | **Exact original user text not preserved** | AI used student-supplied original publisher archives and later documented MD5 validation; raw source ZIPs were deliberately excluded from GitHub. | &#96;documentation/data_provenance.md&#96;, &#96;scripts/00_get_sources.py&#96;, &#96;documentation/data_audit.md&#96; | Part 4 |
| H03 | 2026-11-18 | Student approved methodological decisions A–F, including the original 5:1 sample | **Exact approval words not preserved in the repo prompt log** | AI preserved the approved pilot decisions, disclosed its majority-baseline weakness, and prepared the original model scripts. | &#96;documentation/decision_sheet.md&#96;, &#96;documentation/student_approval_gate.md&#96;, &#96;documentation/wrangling_log.md&#96;, &#96;scripts/reproduce_models.py&#96; | Parts 2, 5, 8 |
| H04 | 2026-11-18 | Student authorized public GitHub publication, excluding raw data and unrelated repos | **Exact original prompt words not preserved; approval and GitHub account recorded in project history** | AI set up the public &#96;tpc12931/music-analytics&#96; repository, GitHub Pages source and .gitignore restrictions. | &#96;README.md&#96;, &#96;.gitignore&#96;, &#96;.github/workflows/&#96;, &#96;docs/index.html&#96;, &#96;documentation/prompt_log.md&#96; | Parts 3, 9, 11 |
| H05 | 2026-11-30 | Repeated user correction about assistant stopping early; 'YOU JUST DID IT AGAIN' is preserved as an excerpt in evidence inventory | **Only quoted excerpt available; not a full original prompt** | AI continued publishing and checking previously incomplete files, revised model/script artifacts, and automated regeneration. | &#96;documentation/rubric_audit.md&#96;, &#96;run_all.sh&#96;, &#96;report/&#96;, &#96;slides/&#96;, &#96;.github/workflows/build-course-artifacts.yml&#96; | Parts 3, 9–12 |
| H06 | 2026-11-30 | User asked for a rubric audit; early complete prompt not archived | **Exact message not preserved; 'audit against directions' is later quoted in student's personal reflection** | AI found the missing eighth slide figure, insufficient initial report content, and GitHub Actions push conflicts, then fixed the issues. | &#96;slides/build_slides.js&#96;, &#96;report/artist_report_template.tex&#96;, &#96;documentation/rubric_audit.md&#96;, &#96;.github/workflows/build-course-artifacts.yml&#96; | Parts 7, 9, 10, 12 |

### GitHub commits that independently corroborate file changes

- **November 18:** [Initial prompt-log file](https://github.com/tpc12931/music-analytics/commit/339476f3f), [source/workspace publication](https://github.com/tpc12931/music-analytics/commit/ab3194f00), and [first source validation work](https://github.com/tpc12931/music-analytics/commit/f09fef37c). Commits do not establish the full original prompts.
- **November 30:** [Artist-history pilot](https://github.com/tpc12931/music-analytics/commit/f05831357), [slide eighth-figure correction](https://github.com/tpc12931/music-analytics/commit/c76e0fa96), [rubric audit](https://github.com/tpc12931/music-analytics/commit/7172dd306), and [CI rebase fix](https://github.com/tpc12931/music-analytics/commit/36e372034).
- **December 7:** [Revised 27-file source package](https://github.com/tpc12931/music-analytics/commit/92143bae2), [generated figures/data/HTML/PDF](https://github.com/tpc12931/music-analytics/commit/770d28d82), and [CI PDF checker fix](https://github.com/tpc12931/music-analytics/commit/e3d6965e9).
- **December 19:** [Personal postmortem](https://github.com/tpc12931/music-analytics/commit/dcc93926a), [final LaTeX revision](https://github.com/tpc12931/music-analytics/commit/974bae81d), [compiled artifact rebuild](https://github.com/tpc12931/music-analytics/commit/05f29c456), and [first extended log](https://github.com/tpc12931/music-analytics/commit/711fb9b92).

## C. Documented failures and returns to earlier parts

| Return | What was tried | Why that did not work | What was changed | Evidence |
|---|---|---|---|---|
| L1 · Data / viability | Use the original charting-only source to identify hits and non-hits. | Too few genuine non-hits for a useful comparison. | Found the expanded MusicOSet archive and checked the publisher's non-hit population. | [Expanded audit](expanded_dataset_validation.md), H01–H02 |
| L2 · Correlation threshold | Original Billboard-hit binary target; then a fixed 5:1 nonhit:hit subset. | Full unsampled cohort failed approximately \|r\|≥0.20 (artist-history r≈0.112); resampling altered the underlying target prevalence. | Kept the old hit study as a documented pilot and used unsampled Spotify numeric popularity plus a **post hoc** score≥20 binary indicator (subject to professor acceptance). | [Current method](artist_submission_method.md), H03, P01–P02 |
| L3 · Date leakage | Treat the publisher's stored release date as necessarily the first release. | 7,653 historically charting tracks had a first chart week on/before that stored release date. | Added chronology screening and a 28-day cutoff for historical artist-week predictors. | [Artist history pilot](artist_vs_song_pilot.md), P01 |
| L4 · Model performance | Interpret ~83.25% original hit-model classification accuracy as strong performance. | The model identified zero actual hits and matched the all-nonhit majority-class baseline. | Reported the confusion matrix/baseline explicitly and changed the primary explanatory question. | [Decision sheet](decision_sheet.md), [revised method](artist_submission_method.md) |
| L5 · Figure/report completeness | Treat initial report/slides as complete. | A prior slide iteration omitted an eighth figure and an earlier report lacked required detail/appendices. | Corrected slide generator, added report references and appendices, reran the builds. | [Eighth-figure commit](https://github.com/tpc12931/music-analytics/commit/c76e0fa96), [report appendix commit](https://github.com/tpc12931/music-analytics/commit/e6241568f) |
| L6 · GitHub Actions | Commit generated artifacts from overlapping actions builds. | Concurrent pushes conflicted; a subsequent PDF audit needed `pdfinfo`. | Serialized/rebased build output commits and installed `poppler-utils`; later build succeeded. | [Rebase fix](https://github.com/tpc12931/music-analytics/commit/36e372034), [poppler fix](https://github.com/tpc12931/music-analytics/commit/e3d6965e9) |
| L7 · Instructor presentation waiver | Keep the old report title-page recording placeholder. | Professor explicitly waived the recording requirement. | Updated report LaTeX/README, generated new final PDF, kept slide PDF for reference. | P03–P04, P12, [LaTeX correction](https://github.com/tpc12931/music-analytics/commit/974bae81d) |
| L8 · Personal postmortem | Use the short initial six-answer reflection. | Only ~379 words, below the 500–800-word requirement. | Student expanded the personal answers and chose 15 ratings; final published answers contain 600 words. | P09–P12, [final postmortem](postmortem.md) |

## D. Three checkable counts against this log

The professor's Prompt 13.1 requests checking **three counts**. The numbers below are reproducible **documented lower bounds** from these identified entries, not estimates of every prompt across inaccessible chat history.

| Check | What can actually be counted | Count | Direct support |
|---|---|---:|---|
| Count 1: explicit project-completion / final-audit requests | P02 (finish outstanding tasks) and P16 (audit everything); they are different preserved messages. | **At least 2** | [P02](#p02), [P16](#p16) |
| Count 2: student-supplied Part 2 drafts before the published revision | P10 (initial under-length six answers) and P11 (expanded six answers). | **2 identified** | [P10](#p10), [P11](#p11) |
| Count 3: clearly documented returns to an earlier part due to an identified problem | L1–L8 (the eight distinct issues described above). | **8 documented cases** | [Section C](#c-documented-failures-and-returns-to-earlier-parts) |

**Verification rule:** The assistant counted and linked these examples, but the professor also asks the **student** to check three counts themselves. Student verification of each against the original conversation is not independently evidenced and should not be falsely marked complete. Older `no record` fields in [the December 18 evidence count snapshot](postmortem_evidence.md) are historical and should not be silently changed into exact historical totals.

## E. Coverage of every assignment section

| Part | Evidence in this log | Status |
|---|---|---|
| 0 · Tools/accounts | H04, P13–P15 | Project accounts used; original sign-in prompts unavailable |
| 1 · Three problem statements | H01, P01–P02 | Research pivot and current question documented |
| 2 · Dataset viability | H01, H03, P01–P02, L1–L2 | Failure/repair documented; instructor acceptance of binary threshold unverified |
| 3 · Project folder/GitHub | H04–H06, P16–P19 | GitHub commits and actual `CLAUDE.md` now present; created retrospectively |
| 4 · Provenance | H02, P02 | Source ZIPs and MD5 documented; exact early prompt unavailable |
| 5 · Cleaning/codebook | H03, P01–P02, L3 | Source-to-final row accounting, date screening and codebook |
| 6 · Exploration | H01, P01–P02 | Twelve findings exist; original pre-analysis expectations were not recorded |
| 7 · Prototyped charts | H05–H06, P02, L5 | Eight current figures and a corrected historical slide mismatch |
| 8 · Numeric and binary regressions | H03, P01–P02, L2–L4 | In-sample model equations/results documented |
| 9 · Reproduction | H05–H06, P02, L6 | One-command build, publisher source checksums, CI passes |
| 10 · Overleaf | P03, P12–P15, L7 | Student-supplied final Overleaf PDF; CI-generated GitHub PDF separately compiled |
| 11 · Interactive HTML | P02, P16 | Eight SVG views, controls, offline page; published |
| 12 · Slides/recording | P04, P12, L7 | Slides available; recording waived |
| 13 · Student assessment | P06–P12, L8 | Fifteen rated tasks and six personal responses published |

**Limitations that remain:** We cannot honestly claim the prompt log has every historic user message or exact date; some early project conversations were not individually preserved. We **did** recover many original short messages and attach the corresponding evidence and files wherever verifiable. This is a better-grounded course submission than fabricated completeness.

## Submission location

The required project prompt log is **this file**: `documentation/prompt_log.md`. The personal AI assessment is separate: [`documentation/postmortem.md`](postmortem.md). Both are linked from the repository's [README](../README.md).
