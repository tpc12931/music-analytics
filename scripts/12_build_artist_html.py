"""Replace the data block in the hand-authored page."""
from pathlib import Path
import json,csv
root=Path(__file__).resolve().parents[1]
page=root/'docs/index.html';tables=root/'outputs/tables'
v=json.loads((tables/'artist_visual_data.json').read_text())
r=json.loads((tables/'artist_submission_results.json').read_text())
cases=''.join(f"<tr><td>{c['case']}</td><td>{c['fitted_popularity']:.2f}</td><td>{c['fitted_popular20_linear_probability']:.3f}</td></tr>" for c in r['scenarios'])
coef=[r[m]['coefficients'] for m in ['numeric_ols','binary_lpm']]
rows=''.join(f'<tr><td>{label}</td><td>{coef[0][k]:+.3f}</td><td>{coef[1][k]*100:+.2f}</td></tr>' for k,label in zip(coef[0],['Intercept']+v['labels'][3:10]))
years=''.join(f"""<tr><td>{d['year']}</td><td>{int(d['n']):,}</td><td>{float(d['mean']):.2f}</td><td>{float(d['share_ge20']):.2%}</td></tr>""" for d in csv.DictReader((tables/'eda/14_release_year.csv').open()))
v['facts']=f"""<details><summary>How the sample was selected</summary><p>911,027 unique tracks → 599,920 recorded between January 1, 2010 and December 29, 2018 → 596,390 after checking first chart dates → 592,784 after dropping 3,606 incomplete records. Artist history uses the first credited artist and a 28-day buffer. No class balancing was applied.</p><table><tr><th>Release year</th><th>Songs</th><th>Mean</th><th>Score ≥20</th></tr>{years}</table></details>
<details><summary>Fitted equations and classification errors</summary><p>For each column, add the intercept to the sum of the coefficients multiplied by their inputs. Each slope gives the change for a one-unit increase holding the other inputs fixed. Divide the percentage-point result by 100 for the linear probability. Binary flags take values 0 and 1. Log history is ln(1 + prior three-year weeks).</p><table><tr><th>Input</th><th>Score points</th><th>Percentage points</th></tr>{rows}</table><table><tr><th>Actual</th><th>Predicted below 20</th><th>Predicted ≥20</th></tr><tr><td>Below 20</td><td>519,754</td><td>6,631</td></tr><tr><td>≥20</td><td>53,226</td><td>13,173</td></tr></table><p>At a cutoff of 0.5, recall is 19.84%. Of all fitted values, 88,322 are negative and none exceed one.</p></details>
<details><summary>Three scenarios with identical song characteristics</summary><p>All three are non-explicit solo tracks with instrumentalness 0.003275, loudness −9.431 dB and energy 0.551. Only chart history changes. These are illustrative in-sample estimates.</p><table><tr><th>Artist history</th><th>Score</th><th>Linear probability</th></tr>{cases}</table></details>"""
marker='<script type="application/json" id="visual-data">'
s=page.read_text();assert s.count(marker)==1
a,b=s.split(marker);rest=b.split('</script>',1)[1]
page.write_text(a+marker+json.dumps(v,separators=(',',':'),ensure_ascii=False).replace('</','<\\/')+'</script>'+rest)
