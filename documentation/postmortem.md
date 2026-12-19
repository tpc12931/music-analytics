# BUAN 314 — AI Assistant Postmortem

**Project:** Does the Artist Matter More Than the Song?  
**Course:** BUAN 314 / 370, Fall 2026  
**Student:** Thomas Coward

## Part 1: Evaluating the AI Assistant Across 15 Tasks

| Task | Rating | Evaluation and evidence | My contribution |
| --- | --- | --- | --- |
| Brainstorming research questions | Strong partner | The assistant helped me explore different research questions involving music popularity, Billboard success, and chart longevity. On November 30, it suggested alternative research directions, including comparing artist history with song characteristics. [Evidence](prompt_log.md) | I established what I wanted to investigate and selected the final research direction. |
| Refining problem statements | Useful with supervision | Our original Billboard-hit research question struggled to meet the assignment's statistical requirements. The revised approach used Spotify popularity and a popularity threshold of 20. However, using two outcomes derived from the same popularity score was a limitation. [Evidence](2026-12-07-build-log.md) | I questioned whether the original research question was viable and requested alternatives. |
| Searching for data | Strong partner | The assistant identified MusicOSet and its expanded dataset containing 911,027 song records. This included non-hit songs by artists who had appeared on the Billboard charts, which was important for comparing hits and non-hits. [Evidence](prompt_log.md) | I directed the search toward datasets that included both successful and unsuccessful songs. |
| Checking data viability | Left more to be desired | The original Billboard-hit outcome failed to meet the approximate correlation requirement of 0.20 in the unsampled data. Using a 5:1 ratio of non-hits to hits increased the correlation but changed the distribution of the data, creating limitations in how the results could be interpreted. [Evidence](decision_sheet.md) | I questioned whether the correlation was sufficient and eventually requested a different research approach. |
| Collecting data and recording provenance | Strong partner | Although the initial automated downloads failed, the assistant documented the original sources and verified the downloaded archives against the publisher's MD5 hashes. [Evidence](data_provenance.md) | I obtained and provided the original ZIP files when the automated download was unsuccessful. |
| Cleaning and preprocessing | Useful with supervision | During preprocessing, the assistant identified 7,653 historical hit records that appeared on the charts on or before their recorded release dates. It addressed this issue with chronology screening and introduced a 28-day pre-release cutoff for artist-history variables. [Evidence](wrangling_log.md) | I reviewed the cleaning approach, approved the original processing decisions, and selected the artist-history research direction. |
| Building the codebook | Useful with supervision | The assistant helped organize the dataset's variables, define newly created variables, and explain how artist-history information was calculated. [Evidence](codebook.md) | I established the overall research direction and approved the approach. |
| Exploratory analysis | Useful with supervision | The assistant developed 12 exploratory questions and generated statistical summaries. The initial analyses also showed how sampling affected the relationship between song characteristics and Billboard success. [Evidence](eda_plan.md) | I questioned the statistical significance, correlations, and usefulness of the results. |
| Prototyping visualizations | Strong partner | The assistant produced eight visualizations for the revised research question. During a review of an earlier version of the presentation, it also identified and corrected a missing visualization. [Evidence](https://github.com/tpc12931/music-analytics/commit/c76e0fa96b9f31b8995f206fbdf2c006d173b705) | I requested a review of the visualizations against the assignment requirements. |
| Interactive HTML report | Strong partner | The assistant developed an interactive HTML report that contained eight visualizations and allowed readers to explore the research findings. [Evidence](2026-12-07-build-log.md) | I provided the requirements for the interactive report and requested that they be implemented. |
| Regression models | Useful with supervision | The original Billboard classification model achieved approximately 83.25% accuracy despite failing to identify any actual hits. The revised Spotify popularity model achieved an in-sample R² of approximately 0.294, compared with 0.145 using audio features alone. These results showed the importance of evaluating models beyond a single performance metric. [Evidence](decision_sheet.md) | I questioned whether the models satisfied the assignment requirements and what their results actually meant. |
| Version control and GitHub | Left more to be desired | There were several occasions when tasks were reported as complete despite outstanding issues. Automated builds also encountered conflicts, which required additional corrections. [Evidence](postmortem_evidence.md) | I repeatedly asked the assistant to finish outstanding work and double-check the deliverables against the requirements. |
| Replication package | Strong partner | The assistant organized the analysis into numbered scripts, documented dependencies, created a master execution command, and tested whether the results could be reproduced. [Evidence](2026-12-07-build-log.md) | I requested a complete, reproducible workflow rather than disconnected analysis scripts. |
| Static report in LaTeX | Useful with supervision | The assistant helped develop a 13-page report containing the research methodology, findings, visualizations, and limitations. A subsequent review identified an outdated presentation-recording placeholder. [Evidence](2026-12-18_final_audit.md) | I provided the Overleaf PDF for review and communicated the professor's updated requirements. |
| Preparing the presentation | Useful with supervision | The assistant helped organize the research findings into slides, prepare the slide PDF, and develop a presentation outline. [Evidence](2026-12-18_final_audit.md) | I provided the presentation requirements and the professor's announcement that recording was no longer necessary. |

## Part 2: Personal Reflection

### 1. Where was the assistant the strongest partner, and why?

The assistant was most helpful when it came to finding suitable datasets and quickly testing different research directions. Finding a dataset that met the assignment requirements was more difficult than I initially expected. The assistant helped me discover MusicOSet, which contained both songs that appeared on the Billboard charts and non-hit songs by artists who had charted. AI allowed me to explore different variables, test their relationships, and determine whether a research question was worth pursuing without spending hours manually testing each possibility. This was especially helpful when I decided to change the research question to focus on whether an artist's previous success mattered more than the characteristics of the song itself.

### 2. Where did the assistant leave the most to be desired, and what did it cost you?

My biggest frustration was that the assistant would sometimes tell me that a task was complete when there was still work left to do. I often had to follow up and ask it to review the assignment requirements again. For example, after the professor announced that recording was no longer required, I found that the report still contained a placeholder for the presentation recording. This cost me additional time because I had to double-check work that I thought had already been completed. I learned not to assume that something was finished simply because the assistant said it was.

### 3. Describe one mistake you caught and one you nearly missed.

One mistake I caught was that the initial statistical results did not necessarily meet the assignment requirements. When reviewing the correlation results, I questioned whether they were strong enough and whether changing the ratio of hits to non-hits affected the validity of the analysis. One mistake I nearly missed was that our original classification model achieved approximately 83.25% accuracy but failed to correctly identify a single Billboard hit. Since roughly 83% of the sampled songs were non-hits, simply predicting every song as a non-hit would have achieved similar accuracy. This showed me why it is important to understand what a performance metric actually represents rather than assuming that a high percentage indicates a good model.

### 4. Compare one early prompt with a later prompt. What changed in how you ask?

An early prompt I used was, “ok so is that good enough or not?” Later in the project, I used more direct prompts, such as “audit against directions.” I learned that being specific about what I wanted the assistant to check produced much better results. Rather than asking general questions, I started providing clearer instructions and asking the assistant to evaluate its work against specific requirements. Asking for an audit helped identify discrepancies between the assignment requirements and the deliverables, such as a missing visualization in the presentation. My earlier prompts were too open-ended and allowed the assistant to make assumptions about what I considered acceptable.

### 5. Which parts could you now do without AI, and which parts could you not?

I believe I could complete the technical aspects of this project without AI if I dedicated enough time to them. This includes cleaning data, conducting exploratory analysis, creating visualizations, building regression models, and interpreting their results. However, completing all of these tasks independently would take me significantly longer. Where AI helped me the most was assembling the report, organizing the project files, documenting the analysis, and updating the materials as the project developed. Every time we changed the research direction, multiple parts of the project had to be updated, and I still needed to check that they were consistent. Having AI assist with these tasks allowed me to spend more time understanding the research itself.

### 6. In three sentences, what would you tell a student starting this project next term?

Spend more time establishing a solid foundation for your project before jumping into the analysis. Make sure your dataset, research question, file structure, and workflow are properly set up from the beginning. This will save you a significant amount of time and prevent you from constantly having to take steps backward to move forward.

## Evidence and related project records

- [Project AI prompt log](prompt_log.md): Major prompts, decisions, and revisions throughout the project. This is an activity summary, not a verbatim export of every chat.
- [AI-assistant evidence inventory](postmortem_evidence.md): Documented examples of successes, mistakes, corrections, and limits in the available log.
- [Data-cleaning and row-accounting record](wrangling_log.md), [model methodology](artist_submission_method.md), and [the December 7 build audit](2026-12-07-build-log.md).
- [GitHub commit history](https://github.com/tpc12931/music-analytics/commits/main): Files and changes published during the project.

The professor's revised December 2026 instructions waived the self-recorded presentation. The written AI postmortem remains part of the deliverables.
