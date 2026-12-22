# BUAN 314–370 — standing project rules

**Added December 21, 2026, during the retrospective prompt-log audit.** This file is the project-rules artifact described in Part 3 of Professor Levkoff's original assignment. It **did not exist at the start of the project**; its creation now does not demonstrate that the rules were automatically followed earlier. ChatGPT and other assistants may not automatically load this file, so users must explicitly provide these rules when needed.

## Roles and academic integrity

- The student owns the research question, modeling decisions, interpretations, instructor communications, and personal postmortem.
- AI may write/run analysis code, draft project documentation and assemble artifacts, but must distinguish verified facts, assumptions, unverified instructor acceptance, and student-only responsibilities.
- Do not invent a user prompt, its date, a file change, a pre-analysis expectation, an evidence count, or a user approval. Write **"not recovered"** when the record is absent.
- The recorded presentation has been waived by the instructor. Keep presentation slides for audit, but do not require a recording link.

## Analysis and source data

- Primary analysis is Python, with the current seven-predictor MusicOSet Artist vs Song retrospective study. Do not silently switch the target, sample, predictor definitions or technique.
- The official course models are two ordinary least-squares regressions, including a linear probability model for the binary outcome. Do not claim held-out validation.
- Keep the official MusicOSet raw publisher ZIP archives in ignored local `data/raw` or download them through the checked source script; never commit raw publisher ZIPs, secrets or personal information.
- Preserve row accounting, dated predictor cutoffs, original source provenance and license caveats. If rows/columns change, update `documentation/wrangling_log.md`; if variables change, update `documentation/codebook.md`.
- Generate outputs with numbered scripts under `scripts/` and `bash run_all.sh`, use fixed random seeds, and do not hand-edit derived tables.

## Required prompt log after every project interaction

Append an entry to `documentation/prompt_log.md` showing:

1. **Date** of the actual user prompt, noting uncertainty if not independently known.
2. **Original user prompt** verbatim. When a long user-supplied document is stored in another tracked file, link to it and label any shortened quotation as an excerpt, never as the full original text.
3. **One-sentence summary** of what the assistant actually did or returned.
4. **Files created or changed**, or **none** when only advice was provided. Link related GitHub commits where known; do not confuse the commit timestamp with the user-message timestamp.
5. **Correction / return to earlier part**, when relevant: what was attempted, why it failed, and what changed.

Do not replace the prompt log with a generic retrospective summary. For historical project work predating this rule, distinguish direct verbatim excerpts from summaries and keep the evidence limitations visible. Do not assert that every original prompt was recovered when some early chats were not available.

## Final artifacts and publishing

- Main public repository: https://github.com/tpc12931/music-analytics
- Final static report: `report/report.pdf`; Overleaf-ready source: `report/report.tex`.
- Interactive report: `docs/index.html`; student postmortem: `documentation/postmortem.md`.
- Keep the README linked to all deliverables. Git commits should describe what and why; do not rewrite history.
- Run `bash run_all.sh` and `scripts/15_verify_submission.py` when changing source code or generated report content. A documentation-only change does not require retraining models or regenerating the PDF.
- No recorded talk required. Submit the **repository URL by email** using exact subject `BUAN 314 / 370 PROJECT F26`, after verifying the recipient with the original instructor notice. The assistant must not claim the email has been sent without evidence.
- Keep the repository **public for at least fourteen days after the actual sent email date**.
