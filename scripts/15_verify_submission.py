"""Audit the revised cross-artifact consistency and bundle shape without external Python deps."""
from pathlib import Path
from zipfile import ZipFile
import subprocess,re,json,hashlib,sys
ROOT=Path(__file__).resolve().parents[1]
R=json.loads((ROOT/'outputs/tables/artist_submission_results.json').read_text())
V=json.loads((ROOT/'outputs/tables/artist_visual_data.json').read_text())
N=R['models_n'];assert N==592784==V['n']==R['numeric_ols']['n']==R['binary_lpm']['n']
processed=ROOT/'data'/'processed'/'song_model_2010_2018.csv.gz'
assert processed.exists() and processed.stat().st_size>1000000,'Missing/empty generated processed song dataset'
assert R['chronology_screen']['rows_in_window_and_chronology_eligible_before_feature_cleaning']-R['chronology_screen']['removed_due_to_missing_predictors_or_artist_id_after_chronology']==N
c=R['binary_lpm']['confusion'];assert sum(c.values())==N
assert c['TP']==13173 and c['FP']==6631 and c['FN']==53226
assert abs(R['r_artist_with_popular20']-.39391424555595284)<1e-10
assert abs(R['numeric_ols']['r2']-.29362049944759794)<1e-10
assert len(list((ROOT/'outputs/tables/eda').glob('*.csv')))==12
figs=sorted((ROOT/'outputs/figures').glob('1[1-8]_*.png'));assert len(figs)==8
pdf=(ROOT/'report/report.pdf');assert pdf.exists() and pdf.stat().st_size>100000
tex=(ROOT/'report/report.tex').read_text()
for f in figs:assert f.name in tex,f'Report missing {f.name}'
assert '@@' not in tex and 'Does the Artist Matter' in tex
p=subprocess.run(['pdfinfo',str(pdf)],capture_output=True,text=True)
assert p.returncode==0 and int(re.search(r'^Pages:\s*(\d+)',p.stdout,re.M).group(1))>=10
html=(ROOT/'docs/index.html').read_text()
assert '@@DATA@@' not in html and html.count('id="chart')==8
assert all(x in html for x in ['id="explorerHistory"','id="explorerCollab"','drawExplorer','drawScatter','drawCorr'])
assert '<script src=' not in html and 'src="https://' not in html and 'src="http://' not in html
assert json.loads(html.split('<script type="application/json" id="visual-data">')[1].split('</script>')[0])['n']==N
ppt=(ROOT/'slides/buan314_presentation_draft.pptx');assert ppt.exists()
with ZipFile(ppt) as z:
 nslides=len([x for x in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml',x)])
 assert nslides==21,f'Expected 21-slide PptxGenJS deck; got {nslides}'
 assert len([x for x in z.namelist() if re.fullmatch(r'ppt/notesSlides/notesSlide\d+\.xml',x)])>=10
slide_pdf=ROOT/'slides/buan314_presentation_draft.pdf';assert slide_pdf.exists()
assert (ROOT/'report/BUAN314_Artist_vs_Song_Overleaf.zip').exists()
with ZipFile(ROOT/'report/BUAN314_Artist_vs_Song_Overleaf.zip') as z:
 names=z.namelist();assert 'main.tex' in names
 assert set('figures/'+f.name for f in figs).issubset(names)
 assert len(names)==9
with open(ROOT/'requirements.txt') as f: req=f.read()
assert all(x in req for x in ('pandas==','statsmodels==','matplotlib==','numpy=='))
with open(ROOT/'package.json') as f: pkg=json.load(f)
assert 'pptxgenjs' in pkg['dependencies']
assert (ROOT/'documentation/eda_plan.md').exists()
assert (ROOT/'documentation/codebook.md').exists()
assert (ROOT/'documentation/data_audit.md').exists()
print(json.dumps({'status':'PASS','n':N,'current_models':2,'generated_figures':len(figs),
                  'eda_tables':12,'report_pages':int(re.search(r'^Pages:\s*(\d+)',p.stdout,re.M).group(1)),
                  'presentation_slides':nslides,'html_inline_svg_views':8,
                  'overleaf_zip_figures':8,'raw_source_archives_committed':False},indent=2))
