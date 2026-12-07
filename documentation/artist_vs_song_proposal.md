# BUAN 314 approved research *direction* — revised research statements

**Topic selected by student in prior conversation:** artist recognition versus song musical characteristics. **Analytical design refreshed December 7, 2026** to remove artificial historical-hit class balancing from the official cohort, after verifying that the unsampled Billboard outcome did not meet the instructor's approximate 0.20 correlation screen. The **new binary outcome** is an exploratory Spotify score threshold (>=20), mechanically derived from the numeric popularity outcome. Student and professor should verify this trade-off is academically acceptable.

**Central question:** Does an artist's established Billboard-derived chart history add more information about a song's *later Spotify popularity snapshot* than acoustic traits and release metadata alone?

### Descriptive statement

A music-platform discovery editor needs to understand how recorded 2010–2018 songs with different amounts of already-known artist chart exposure differ in *later* Spotify popularity, older Billboard hit status, solo/collaboration, explicit designation, instrumentalness, energy, and loudness. The unit is a single source song, and the value is better context for deciding which unfamiliar releases deserve a human review.

### Predictive statement (two course OLS outcomes)

At a recorded song release date, estimate a later Spotify popularity score from 0 to 100 and a binary indicator that the same score will reach 20 or above, using pre-release plausible song characteristics and lagged artist-chart history. Both models must be standard ordinary least squares on the same fully screened source rows, not logistic regression, and be assessed *in-sample*, per course directions. The binary outcome is a post hoc, thresholded form of the numeric outcome, so it should not be described as a second independent measure of commercial hit success or as Billboard entry.

### Prescriptive statement (proposal only)

Given a fixed number of weekly discovery-editor listening slots, a lead might assign those slots to incoming tracks to maximize expected useful discoveries while keeping time and diversity constraints. This is a proposed business decision, not a claim that current retrospectively fitted scores can be deployed for automated promotion or Sonora song investments.

**Method note:** 592,784 source songs survive the 2010–2018 date/chronology screen and seven-predictor completeness filter. Artist history is counted at least 28 days before recorded release. Later Spotify artist popularity and follower snapshots are excluded to prevent evident leakage. See [detailed results](artist_submission_method.md), [row-accounting](wrangling_log.md), and [latest submission checklist](submission_checklist.md).
