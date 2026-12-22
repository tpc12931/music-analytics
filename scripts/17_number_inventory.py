"""Map printed numbers to output rows and document constants. The context column is the source line."""
import csv,json,re
from pathlib import Path
import pandas as pd,numpy as np
root=Path(__file__).resolve().parents[1]
tables=root/'outputs/tables'
r=json.loads((tables/'artist_submission_results.json').read_text())
V=json.loads((tables/'artist_visual_data.json').read_text())
df=pd.read_csv(root/'data/processed/song_model_2010_2018.csv.gz')
fields=r['features'];y=df.popular20.values
x=np.column_stack((np.ones(len(df)),df[fields].to_numpy()))
b=r['binary_lpm']
pr=x@np.array([b['coefficients'][k] for k in ['const']+fields])
assert sum(pr<-.30)==38 and sum(pr<0)==88322 and sum(pr>1)==0
assert (df.release_date.str[:4].value_counts().sort_index().to_numpy()==pd.read_csv(tables/'eda/14_release_year.csv').n).all()
assert abs(df.artist_log_weeks_3y.corr(df.artist_chart_active_1y)-.76)<.0005
assert len(df)==592784 and df.primary_artist_id.nunique()==9360
assert np.allclose(df[V['correlation_fields']].corr(),V['correlation'],atol=.0000051)
assert np.array_equal(np.histogram(pr,bins=V['probability_edges'])[0],sum(np.array(h['counts']) for h in V['probability_histograms'].values()))
for name,col in [('numeric_ols','popularity'),('binary_lpm','popular20')]:
 m=r[name]
 beta=np.linalg.solve(x.T@x,x.T@df[col].to_numpy())
 assert np.allclose(beta,list(m['coefficients'].values()),atol=1e-8)
 assert np.isclose(np.sqrt(np.mean((df[col]-x@beta)**2)),m['rmse'])
for v in V['explorer']:
 subset=df
 for k,f in [('history','artist_chart_active_1y'),('collab','collab_01')]:
  if v[k]!=-1:subset=subset[subset[f]==v[k]]
 assert len(subset)==v['n'] and np.isclose(subset.popularity.mean(),v['mean']) and np.isclose(subset.popular20.mean(),v['popular20_rate'])
lines=(root/'report/report.tex').read_text().splitlines()
macros=dict(re.findall(r'\\newcommand\{\\(\w+)\}\{([\d.,]+)\}', '\n'.join(lines)))
def ref(i):
 if 105<=i<=113:return 'eda/14_release_year.csv row '+str(i-103)+' (year, n, mean, median, share_ge20 × 100)'
 if 229<=i<=243:return 'documentation/codebook.md processed field '+str(i-228)+' and eda/13_descriptive_statistics.csv'
 for a,b,name in [(1,12,'LaTeX dimensions, palette or citation'),(13,26,'results JSON: model summary and correlations'),(27,44,'Course, identity, date or project URL'),(45,49,'results JSON: models_n, popular20_share, r_artist_with_popularity, r_artist_with_popular20, numeric_ols, binary_lpm'),(50,58,'Business definitions and assumptions in proposal.md'),(59,65,'results JSON: original_expanded, models_n, hit_n, chronology_screen'),(66,79,'codebook.md: field definitions and 28-day cutoff'),(80,99,'results JSON: original_expanded, chronology_screen, hit_n, popular20_n and wrangling_log.md'),(100,104,'eda/13_descriptive_statistics.csv row 2 and popular20 definition'),(114,122,'eda/02_recent_chart_activity.csv rows 2–3'),(123,127,'eda/05_scatter_supplement_sample.csv rows 2–5 and sample size'),(128,135,'eda/04_recent_chart_by_collaboration.csv rows 2–5, q05 and q95 in results JSON groups'),(136,142,'eda/08_threshold_popularity_by_artist_history.csv rows 2 and 6'),(143,149,'eda/06_full_correlation_heatmap.csv, history × outcomes and recent flag. Screen 0.20 from course.'),(150,162,'results JSON: numeric_ols.coefficients and eda/09_numeric_model_fit.csv rows 2–3'),(163,164,'Illustrative error value and models_n'),(165,181,'results JSON: binary_lpm.coefficients (slopes × 100 for percentage points), cutoff 0.5 and eda/10_binary_confusion.csv'),(182,188,'eda/11_linear_probability_limits.csv and independent fitted-score count in scripts/17_number_inventory.py'),(189,193,'eda/18_scenarios.csv constant inputs and history flag'),(194,196,'eda/18_scenarios.csv row '+str(i-192)),(197,205,'eda/17_scenario_arithmetic.csv rows 2–17 and illustrative case 1'),(206,215,'Model definitions, 0.5 cutoff and source license'),(216,228,'Publisher references, codebook and study design'),(244,259,'wrangling_log.md and results JSON chronology_screen. Pilot ratio is historical.'),(260,999,'Course screen, prompt log or assessment structure')]:
  if a<=i<=b:return name
with (root/'documentation/report_numbers.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['tex_line','value_as_printed','source_or_design_basis','source_context'])
 for i,s in enumerate(lines,1):
  s=re.sub(r'\\([A-Za-z]+)',lambda m:macros.get(m[1],m[0]),s)
  for m in re.finditer(r'(?<![A-Za-z])[-+]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:\\%)?',s):
   w.writerow([i,m[0],'Formatting or figure file number' if 'includegraphics' in s else ref(i),s])
print('Independent coefficients, RMSE, all explorer groups, correlations and histogram checked.')
