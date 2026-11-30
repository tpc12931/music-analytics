# BUAN 314 — Exploration questions and observed findings

**Audit note (2026-11-30):** This is a retrospective summary. The student's expectations before looking at each result were not contemporaneously recorded. Do not invent or backdate them.

| Question / unit | Evidence | Finding and limitation |
|---|---|---|
| What distinguishes popularity by Billboard label? One song | Figure 01, 71,411 complete modeled rows | Later Spotify popularity differs between historical labels; this is not a causal release-day forecast. |
| Which audio features relate to outcomes? One song | Correlation heatmap, figure 04 | Full-source popularity is correlated with loudness and instrumentalness (about +0.254 and -0.251), but the full-source Billboard label does not pass the approximately 0.20 threshold on available pre-outcome audio fields. |
| Do categorical labels modify associations? One song | Figures 02 and 03 | Explicitness and collaboration are used as binary categories alongside audio features. Group differences may reflect marketing, artist selection or historical confounding. |
| How well do the two required linear models summarize outcomes? One song | Figures 05, 06, 08 and output tables | Popularity R²=0.168, RMSE=16.50; hit model R²=0.062 and 0 true positives at a 0.5 cutoff. |
| Do already-charting songs remain on Billboard? One song's eight subsequent chart weeks | Figure 07; n=2,479 | 705 have no additional chart appearances; 1,053 appear for all eight following weeks. Weekly chart presence does not measure stream counts. |

## Missing before/after exploration record

The professor asks for what the student expected and what the student found for each sub-question. The existing conversation supports the above findings but does not reliably show a prior expectation for every one. Student should supply this in their own words rather than having the assistant backfill it.

## Replication

Source MusicOSet expanded and original weekly chart ZIPs; fixed seed 314, approved 5:1 sample. Scripts are in scripts/, tables in outputs/tables, figures in outputs/figures. The full-source correlation limitation is explained in documentation/dataset_viability.md.