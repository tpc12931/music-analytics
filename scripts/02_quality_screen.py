"""Inspect full expanded MusicOSet numeric/categorical coverage and correlations.
Read-only, pre-sampling dataset feasibility audit. Never select predictors based on target leakage.
"""
from pathlib import Path
import os,json,zipfile
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
D=Path(os.environ.get("BUAN_DATA_DIR",ROOT/"data"/"raw"))
archive=Path(os.environ.get("BUAN_EXPANDED_ZIP",D/"additional.zip"))
with zipfile.ZipFile(archive) as z:
    with z.open("hits_dataset.csv") as f:h=pd.read_csv(f,sep="\t",low_memory=False)
    with z.open("nonhits_dataset.csv") as f:n=pd.read_csv(f,sep="\t",low_memory=False)
h["hit"]=1;n["hit"]=0
full=pd.concat([h,n],ignore_index=True)
num=["popularity","track_number","num_artists","num_available_markets","duration_ms","key","mode","time_signature","acousticness","danceability","energy","instrumentalness","liveness","loudness","speechiness","valence","tempo"]
audit={"rows":int(len(full)),"columns":list(full.columns),"numeric_invalid":{},"categorical":{},"correlations":{}}
for c in num:
    parsed=pd.to_numeric(full[c],errors="coerce")
    audit["numeric_invalid"][c]={"unparseable_nonnull":int((parsed.isna()&full[c].notna()).sum()),"missing":int(parsed.isna().sum())}
    full[c]=parsed
for c in ["song_type","explicit","mode","key","time_signature"]:
    audit["categorical"][c]={str(k):int(v) for k,v in full[c].value_counts(dropna=False).head(30).items()}
full["explicit_01"]=full["explicit"].map({True:1,False:0,"True":1,"False":0})
full["collab_01"]=(full["song_type"]=="Collaboration").astype(int)
safe_inputs=["instrumentalness","danceability","loudness","valence","acousticness","energy","speechiness","duration_ms","tempo","collab_01","explicit_01"]
for target in ["hit","popularity"]:
    audit["correlations"][target]={}
    for c in safe_inputs:
        z=full[[c,target]].dropna()
        r=z[c].corr(z[target])
        audit["correlations"][target][c]={"r":None if pd.isna(r) else float(r),"complete_pairs":len(z)}
audit["warning"]="The hit-outcome audio-feature correlations on the full corpus are below the assignment's approximately 0.20 criterion; 5:1 case/control sampling changes label prevalence and correlation. Not a prospective hit forecast."
out=ROOT/"outputs"/"tables";out.mkdir(parents=True,exist_ok=True)
(out/"full_corpus_screen.json").write_text(json.dumps(audit,indent=2))
print(json.dumps({k:v for k,v in audit.items() if k not in ["categorical","columns","numeric_invalid"]},indent=2))
