"""Refresh the self-contained interactive report's data from processed output.
The authored HTML/CSS/JS is already in docs/index.html. This script replaces ONLY
the JSON data payload, preserving its offline rendering and interaction code.
Run after 05_provisional_analysis.py. No external network libraries are loaded.
"""
from pathlib import Path
import json,re
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
TABLES=ROOT/"outputs"/"tables"
HTML=ROOT/"docs"/"index.html"
sample=pd.read_csv(TABLES/"plot_sample_1500.csv")
model_results=json.loads((TABLES/"provisional_model_results.json").read_text())
necessary=["popularity","hit","loudness","instrumentalness","explicit_01","collab_01","pred_popularity","pred_hit"]
missing=[col for col in necessary if col not in sample.columns]
if missing:raise ValueError(f"Missing processed columns: {missing}")
songs=[]
for row in sample[necessary].itertuples(index=False,name=None):
    pop,hit,loud,instr,explicit,collab,fitpop,fithit=row
    songs.append({"pop":int(pop),"hit":int(hit),"loud":round(float(loud),2),
       "instrument":round(float(instr),3),"explicit":int(explicit),
       "collab":int(collab),"fitpop":round(float(fitpop),2),
       "fithit":round(float(fithit),3)})
data={"songs":songs,"results":model_results,
      "chartWeeks":model_results["weekly_secondary"]["next8_chart_weeks_counts"]}
html=HTML.read_text(encoding="utf-8")
pattern=r"const DATA=\{.*?\}; const S=DATA\.songs;"
replacement="const DATA="+json.dumps(data,separators=(",",":"),ensure_ascii=False)+"; const S=DATA.songs;"
new,n=re.subn(pattern,lambda _:replacement,html,count=1,flags=re.DOTALL)
if n!=1:raise RuntimeError("Could not find the expected one-line DATA object in docs/index.html")
if "</script></body></html>" not in new:raise RuntimeError("Template incomplete")
HTML.write_text(new,encoding="utf-8")
print(f"Updated embedded report data from {len(sample)} sampled records; {len(new)} HTML characters.")
