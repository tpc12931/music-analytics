"""Package the verified source PDF project for Overleaf 'New Project -> Upload Project'."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
ROOT=Path(__file__).resolve().parents[1]
out=ROOT/'report'/'BUAN314_Artist_vs_Song_Overleaf.zip'
figs=sorted((ROOT/'outputs/figures').glob('1[1-8]_*.png'))
assert len(figs)==8
with ZipFile(out,'w',ZIP_DEFLATED) as z:
 z.write(ROOT/'report/report.tex','main.tex')
 for f in figs:z.write(f,'figures/'+f.name)
print('Overleaf ZIP:',out,'figures:',len(figs))
