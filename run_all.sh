#!/usr/bin/env bash
# Rebuild student-approved MusicOSet outputs, without changing publisher ZIPs.
set -euo pipefail
cd "$(dirname "$0")"
: "${BUAN_DATA_DIR:=$PWD/data/raw}"
export BUAN_DATA_DIR
python scripts/01_source_audit.py
python scripts/02_quality_screen.py
python scripts/05_provisional_analysis.py
python scripts/07_quality_and_scenarios.py
python scripts/08_sampling_sensitivity.py
python scripts/06_build_interactive.py
python scripts/09_artist_history_pilot.py
(cd report && pdflatex -interaction=nonstopmode -halt-on-error report.tex)
node slides/build_slides.js
if command -v libreoffice >/dev/null 2>&1; then
  libreoffice -env:UserInstallation=file:///tmp/buan314-localoffice --headless --convert-to pdf --outdir slides slides/buan314_presentation_draft.pptx
else
  echo "LibreOffice unavailable: export generated PPTX to PDF separately."
fi
echo "Reproduction complete. These are in-sample associations, not future-hit forecasts."
