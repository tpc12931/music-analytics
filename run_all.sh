#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python scripts/00_get_sources.py
python scripts/10_artist_submission.py
python scripts/16_validate_processed.py
python scripts/11_build_artist_report.py
python scripts/14_eda_tables.py
python scripts/12_build_artist_html.py
node slides/build_artist_slides.js
(cd report && pdflatex -interaction=nonstopmode -halt-on-error report.tex >/dev/null && pdflatex -interaction=nonstopmode -halt-on-error report.tex >/dev/null)
if command -v libreoffice >/dev/null 2>&1; then
  rm -f slides/buan314_presentation_draft.pdf
  libreoffice -env:UserInstallation="file:///tmp/buan314-lo-$$" --headless --convert-to pdf --outdir slides slides/buan314_presentation_draft.pptx >/dev/null
else
  echo "NOTICE: LibreOffice unavailable; regenerate slides PDF in a converter or on GitHub Actions." >&2
fi
python scripts/13_package_overleaf.py
python scripts/15_verify_submission.py
echo "SUCCESS: New artist report, website, eight figures, slide deck, model tables, and Overleaf import ZIP built."
