# Does the Artist Matter More Than the Song?

Thomas Coward · University of San Diego · BUAN 314/370 · Fall 2026

Adding two measures of artist chart history to five song characteristics raised the in-sample share of explained variation from 14.5% to 29.4% across 592,784 tracks. The classifier identified 19.84% of songs scoring at least 20. The results describe this catalog and cannot validate release-day forecasts.

## Deliverables

[Static report](report/report.pdf) · [Overleaf project](report/BUAN314_Artist_vs_Song_Overleaf.zip) · [LaTeX](report/report.tex) · [Offline interactive report](docs/index.html) · [Public page](https://tpc12931.github.io/music-analytics/) · [Slides](presentation/Artist_vs_Song.pdf) · [Editable slides](presentation/Artist_vs_Song.pptx) · [AI postmortem](documentation/postmortem.md)

On December 22, Thomas confirmed that Professor Levkoff waived the recording and verbally approved the binary model. The threshold was selected during exploration and uses the same Spotify score as the numeric model.

## Business questions


**Descriptive.** A music-discovery editor needs to describe how recorded 2010–2018 song releases differ in later Spotify popularity and historical Billboard appearance according to prior artist-chart activity, instrumentalness, loudness, energy, explicit status, and collaboration. Each observation is a song, not a stream or market week.

**Predictive.** At the recorded release date, estimate (a) later Spotify popularity snapshot (0–100), and (b) whether that same snapshot reaches 20 or more (yes/no), based on five acoustic/metadata and two dated artist-history features. Both are ordinary least squares on the same 592,784 observed/fitted rows; the yes/no fit is a linear probability model at a 0.5 cutoff. These are **retrospective explanations**, not time-forward predictions. The binary outcome is a thresholded version of the numeric outcome, not independently defined success.

**Prescriptive proposal only.** An editorial manager might allocate a fixed number of weekly listening/spotlight review slots to candidates, maximizing useful discovery while meeting staffing and representation/breadth constraints. **No optimization is implemented**, pending real prospective data and a demonstrably useful model.

## Source and project map

Silva, Mota and Moro, [MusicOSet v2](https://zenodo.org/records/4904639), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This study filters tracks, joins historical chart activity and constructs variables and visualizations. The catalog is restricted to artists represented in chart history.

- **documentation/** contains the [proposal](documentation/proposal.md), [provenance](documentation/data_provenance.md), [data audit](documentation/data_audit.md), [codebook](documentation/codebook.md), [wrangling log](documentation/wrangling_log.md), [exploration plan](documentation/eda_plan.md), [interaction plan](documentation/interactive_plan.md), [number audit](documentation/report_number_audit.md), [prompt log](documentation/prompt_log.md) and [evidence inventory](documentation/postmortem_evidence.md).
- **data/raw/** and **data/processed/** hold regenerated inputs and the analysis file locally. Publisher archives are downloaded and verified automatically.
- **scripts/** and **slides/** contain the build code. **outputs/** contains [tables](outputs/tables/eda) and [figures](outputs/figures). The variable distribution sheet supplements the eight report graphics.
- **report/**, **docs/** and **presentation/** contain the deliverables. Historical 5:1 sampling results are separate from the current analysis.

## Reproduction

Install Python 3.12 or 3.13, Node.js 22 or 24, TeX Live with pdflatex and the extra LaTeX packages, Poppler (pdfinfo) and LibreOffice (soffice). Run these commands in the project root.

    python -m pip install -r requirements.txt
    npm install
    bash run_all.sh

The clean build took 63 seconds with packages and the two publisher ZIPs already available. Allow extra time for installation and download. For offline input put the two ZIPs in data/raw or set BUAN_DATA_DIR to their folder. For Overleaf upload the report ZIP as a new project and compile main.tex.

| Script | Inputs | Outputs | Dependencies |
|---|---|---|---|
| 00_get_sources.py | Zenodo archives | Verified originals and inventory | Python |
| 10_artist_submission.py | Two archives | Clean cohort, OLS models, scenario data, eight PNGs | pandas, NumPy, SciPy, Matplotlib |
| 16_validate_processed.py | Processed CSV and JSON | Row, field and accounting checks | pandas, NumPy |
| 11_build_artist_report.py | Model JSON and LaTeX template | Report source | Python |
| 14_eda_tables.py | Clean tracks and JSON | 20 tables and variable distributions | pandas, NumPy, Matplotlib |
| 12_build_artist_html.py | Handwritten page and summary data | Standalone HTML | Python |
| check_controls.cjs | HTML | Simulated control tests | Node.js |
| slides/build_artist_slides.js | PNGs and JSON | PowerPoint | PptxGenJS 4.0.0 |
| 13_package_overleaf.py | Report and PNGs | Overleaf ZIP | Python |
| 15_verify_submission.py | Rebuilt outputs | Consistency checks | Python, pdfinfo |
| 17_number_inventory.py | Source, tables and processed cohort | Numeric reference inventory and regression checks | pandas, NumPy |

[Comparison of 39 artifacts](documentation/rebuild_comparison.csv). A clean directory received scripts and source documents, with no copied result tables or charts. Inputs were independently checksum-verified. PDF comparisons use rendered pages and archive comparisons use uncompressed contents, excluding PowerPoint document properties. The published GitHub copy and a new network download were outside this test.

## AI disclosure

AI helped explore sources, write and debug code, construct figures, revise report text and prepare deliverables. The [prompt log](documentation/prompt_log.md) distinguishes recovered messages from summaries. Some early prompts were not preserved. The [exploration plan](documentation/eda_plan.md) records the original expectation as recalled on December 22. No contemporaneous slope predictions were recovered. The reflection concerns the earlier project stages. The December 22 revisions are documented separately.
