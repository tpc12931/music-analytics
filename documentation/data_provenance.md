# Data provenance

Silva, M. O., Mota, E., and Moro, M. M. (2019). *MusicOSet: An Enhanced Open Dataset for Music Data Mining*, version 2. [Zenodo record 4904639](https://doi.org/10.5281/zenodo.4904639).

The record labels its license “Creative Commons Attribution 4.0 International” ([Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)). This project filters the original catalog, constructs artist-history fields, fits regressions and draws new figures. The download script retrieves publisher archives directly. No raw archives are included.

## Acquisition and identity

The following local creation times are filesystem evidence in Pacific time. The original download completion times were not logged independently. The current reproduction uses scripts/00_get_sources.py and checks each MD5 before any processing.

| Publisher archive | Bytes | Local creation, Nov 18, 2026 | MD5 |
|---|---:|---|---|
| [additional.zip](https://zenodo.org/records/4904639/files/additional.zip?download=1) | 58,465,628 | 15:08:21 | 88626a90c7f4bdf0cfdb6c39a2c2fd31 |
| [musicoset_popularity.zip](https://zenodo.org/records/4904639/files/musicoset_popularity.zip?download=1) | 12,427,519 | 15:03:09 | f14c16252f1cb3af49f5f8fad56deaaa |

| Tab-separated input used | Bytes uncompressed | Rows excluding header | Columns |
|---|---:|---:|---:|
| hits_dataset.csv | 2,302,820 | 11,959 | 24 |
| nonhits_dataset.csv | 182,212,758 | 899,068 | 24 |
| musicoset_popularity/artist_chart.csv | 23,758,281 | 530,379 | 5 |
| musicoset_popularity/song_chart.csv | 10,602,279 | 250,392 | 5 |

## Coverage and exclusions

MusicOSet joins US Billboard-derived chart history with Spotify track identifiers, audio attributes, release metadata and snapshot popularity. The expanded files have one row per track. The two chart tables have weekly observations for artists and songs. The main study covers recorded releases from January 1, 2010 through December 29, 2018. The publisher drew nonhits from artists who also had charting work, so the study cannot represent every new release. Release dates can reflect reissues. The first credited artist is only a proxy for collaborations. Collection-time Spotify scores cannot establish first-week performance.

An earlier pilot also used musicoset_metadata.zip. The current pipeline does not require that file.
