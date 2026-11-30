"""OLS hit-model sensitivity to approved 1:1, 2:1, 5:1 and 10:1 non-hit sampling."""
import os,zipfile,json
from pathlib import Path
import numpy as np,pandas as pd,statsmodels.api as sm
ROOT=Path(__file__).resolve().parents[1]
DATA_DIR=Path(os.environ.get("BUAN_DATA_DIR",ROOT/"data"/"raw"))
archive=Path(os.environ.get("BUAN_EXPANDED_ZIP", DATA_DIR/"additional.zip"))
with zipfile.ZipFile(archive) as z:
    with z.open("hits_dataset.csv") as f:h=pd.read_csv(f,sep="\t",low_memory=False)
    with z.open("nonhits_dataset.csv") as f:n=pd.read_csv(f,sep="\t",low_memory=False)
h["hit"]=1;n["hit"]=0
out={}
for ratio in [1,2,5,10]:
    rng=np.random.RandomState(314)
    sampled=n.iloc[rng.choice(len(n),size=ratio*len(h),replace=False)]
    d=pd.concat([h,sampled],ignore_index=True)
    for col in ["instrumentalness","loudness","energy"]:
        d[col]=pd.to_numeric(d[col],errors="coerce")
    d["explicit_01"]=d.explicit.map({True:1,False:0,"True":1,"False":0})
    d["collab_01"]=(d.song_type=="Collaboration").astype(int)
    predictors=["instrumentalness","loudness","energy","explicit_01","collab_01"]
    d=d.dropna(subset=predictors)
    x=sm.add_constant(d[predictors]);y=d.hit
    fit=sm.OLS(y,x).fit();prob=fit.predict(x);pred=(prob>=.5).astype(int)
    metrics={"n":len(d),"sample_hit_share":float(y.mean()),"r2":float(fit.rsquared),
        "accuracy":float((pred==y).mean()),"majority_baseline":float(max(y.mean(),1-y.mean())),
        "recall":float(pred[y==1].mean()),
        "precision":float(y[pred==1].mean()) if pred.any() else None,
        "predicted_hit_share":float(pred.mean()),
        "out_of_bounds":float(((prob<0)|(prob>1)).mean()),
        "instrumentalness_r":float(d.instrumentalness.corr(y))}
    out[f"{ratio}:1"]=metrics
    print(ratio,metrics,flush=True)
p=ROOT/"outputs"/"tables"/"sampling_sensitivity.json"
p.parent.mkdir(parents=True,exist_ok=True)
p.write_text(json.dumps(out,indent=2))
