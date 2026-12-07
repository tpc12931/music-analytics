"""Fill current verified model numbers into the Overleaf-compatible LaTeX source."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
r=json.loads((ROOT/'outputs/tables/artist_submission_results.json').read_text())
num=r['numeric_ols'];binary=r['binary_lpm']
format_num=lambda v:f'{v:+.3f}'
n=num['coefficients'];b=binary['coefficients']
def equation(c):
  # Keep small enough for one display math line on a letter page.
  s=f"{c['const']:.3f}"
  for k,letter in [('instrumentalness','I'),('loudness','L'),('energy','E'),('explicit_01','X'),('collab_01','C'),('artist_log_weeks_3y','H'),('artist_chart_active_1y','R')]:
    v=c[k];s+=f" {'+' if v>=0 else '-'} {abs(v):.3f}{letter}"
  return s
val={'N':f"{r['models_n']:,}",'N_HIGH':f"{r['popular20_n']:,}",
 'HIGH_RATE':f"{100*r['popular20_share']:.2f}",
 'POP_R':f"{r['r_artist_with_popularity']:.3f}",'HIT_R':f"{r['r_artist_with_popular20']:.3f}",
 'NUM_R2':f"{num['r2']:.3f}",'NUM_R2_BASE':f"{r['audio_only_numeric_ols']['r2']:.3f}",
 'RMSE':f"{num['rmse']:.2f}",'BIN_R2':f"{binary['r2']:.3f}",
 'BIN_R2_BASE':f"{r['audio_only_binary_lpm']['r2']:.3f}",
 'ACCURACY':f"{100*binary['accuracy']:.2f}",'BASE_ACCURACY':f"{100*binary['majority_baseline']:.2f}",
 'RECALL':f"{100*binary['recall']:.2f}",'OUT_OF_RANGE':f"{100*binary['outside_0_1_share']:.2f}",
 'NUM_EQ':equation(n),'BIN_EQ':equation(b)}
for k,mark in [('instrumentalness','I'),('loudness','L'),('energy','E'),('explicit_01','X'),('collab_01','C'),('artist_log_weeks_3y','H'),('artist_chart_active_1y','R')]:
 val[f'SLOPE_{mark}_NUM']=format_num(n[k]);val[f'SLOPE_{mark}_BIN']=f'{100*b[k]:+.2f}'
for key,v in binary['confusion'].items():val[key]=f'{v:,}'
for i,sc in enumerate(r['scenarios'],1):
 val[f'CASE{i}_POP']=f"{sc['fitted_popularity']:.1f}"
 val[f'CASE{i}_BIN']=f"{sc['fitted_popular20_linear_probability']:.3f}"
s=(ROOT/'report/artist_report_template.tex').read_text()
for k,v in val.items():s=s.replace('@@'+k+'@@',v)
assert '@@' not in s,'Unfilled report placeholder'
(ROOT/'report/report.tex').write_text(s)
print('Report source rebuilt:',ROOT/'report/report.tex')
