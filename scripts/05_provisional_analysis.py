"""Student-approved exploratory analysis. Outputs figures and model tables from MusicOSet ZIPs.
Uses 5:1 hit/nonhit sample and fixed random seed 314; no files in source ZIPs are edited.
"""
from pathlib import Path
import os, zipfile, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import statsmodels.api as sm

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"outputs"; FIG=OUT/"figures"; TAB=OUT/"tables"
DIR=Path(os.environ.get("BUAN_DATA_DIR",ROOT/"data"/"raw"))
EXP=Path(os.environ.get("BUAN_EXPANDED_ZIP",DIR/"additional.zip"))
WEEKLY=Path(os.environ.get("BUAN_WEEKLY_ZIP",DIR/"musicoset_popularity.zip"))
for p in [OUT,FIG,TAB]:p.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(EXP) as z:
    with z.open("hits_dataset.csv") as f:h=pd.read_csv(f,sep="\t",low_memory=False)
    with z.open("nonhits_dataset.csv") as f:n=pd.read_csv(f,sep="\t",low_memory=False)
h["hit"]=1;n["hit"]=0
rng=np.random.RandomState(314)
df=pd.concat([h,n.iloc[rng.choice(len(n),size=5*len(h),replace=False)]],ignore_index=True)
for c in ["popularity","instrumentalness","loudness","energy","danceability","tempo","valence","duration_ms","speechiness"]:
    df[c]=pd.to_numeric(df[c],errors="coerce")
df["explicit_01"]=df["explicit"].map({True:1,False:0,"True":1,"False":0})
df["collab_01"]=(df["song_type"]=="Collaboration").astype(int)
cols=["instrumentalness","loudness","energy","explicit_01","collab_01"]
d=df.dropna(subset=cols+["hit","popularity"]).copy()
X=sm.add_constant(d[cols])
result={}
for target in ["popularity","hit"]:
    y=d[target];fit=sm.OLS(y,X).fit();pred=fit.predict(X);d["pred_"+target]=pred
    info={"n":int(len(y)),"r2":float(fit.rsquared),"coefficients":{k:round(float(v),5) for k,v in fit.params.items()},"pvalues":{k:float(v) for k,v in fit.pvalues.items()}}
    if target=="popularity":
        info["rmse"]=float(np.sqrt(np.mean((pred-y)**2)))
    else:
        yy=(pred>=0.5).astype(int)
        info["accuracy"]=float((yy==y).mean())
        info["majority_accuracy"]=float(max(y.mean(),1-y.mean()))
        info["fraction_predictions_outside_0_1"]=float(((pred<0)|(pred>1)).mean())
        info["confusion"]={"tn":int(((yy==0)&(y==0)).sum()),"fp":int(((yy==1)&(y==0)).sum()),"fn":int(((yy==0)&(y==1)).sum()),"tp":int(((yy==1)&(y==1)).sum())}
    result[target]=info
d[cols+["hit","popularity","pred_hit","pred_popularity"]].sample(n=1500,random_state=314).to_csv(TAB/"plot_sample_1500.csv",index=False)
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,"figure.figsize":(9,5.7)})
def save(i,name):
    plt.tight_layout();plt.savefig(FIG/f"{i:02d}_{name}.png",dpi=170);plt.close()
plt.figure()
plt.hist([d.loc[d.hit==0,"popularity"],d.loc[d.hit==1,"popularity"]],bins=np.arange(0,105,5),label=["Non-hit","Billboard hit"],density=True,alpha=.7)
plt.xlabel("Spotify popularity (collection-time snapshot)");plt.ylabel("Density")
plt.title("Popularity differs across historical labels · approved 5:1 sample");plt.legend();save(1,"popularity_distribution")
plt.figure()
groups=[d.loc[(d.hit==hh)&(d.explicit_01==e),"instrumentalness"] for hh in [0,1] for e in [0,1]]
plt.boxplot(groups,tick_labels=["Nonhit nonexplicit","Nonhit explicit","Hit nonexplicit","Hit explicit"],showfliers=False)
plt.xticks(rotation=12);plt.ylabel("Instrumentalness");plt.title("Audio feature by hit and explicit labels")
save(2,"instrumentalness_by_two_categories")
sub=d.sample(n=min(3000,len(d)),random_state=314)
plt.figure()
for hh in [0,1]:
    for cc in [0,1]:
        z=sub[(sub.hit==hh)&(sub.collab_01==cc)]
        plt.scatter(z.loudness,z.popularity,s=14,alpha=.35,label=f'{"Hit" if hh else "Nonhit"} · {"Collab" if cc else "Solo"}',marker="^" if cc else "o")
plt.xlabel("Loudness (dB)");plt.ylabel("Spotify popularity")
plt.title("Popularity, loudness, hit label & collaboration");plt.legend(fontsize=8,ncol=2)
save(3,"loudness_scatter")
c=d[["popularity","hit","instrumentalness","loudness","energy","explicit_01","collab_01"]].corr()
plt.figure(figsize=(8,6));plt.imshow(c,vmin=-1,vmax=1,cmap="coolwarm")
plt.xticks(range(len(c)),c.columns,rotation=45,ha="right",fontsize=9)
plt.yticks(range(len(c)),c.index,fontsize=9)
for i in range(len(c)):
    for j in range(len(c)):plt.text(j,i,f"{c.iloc[i,j]:.2f}",ha="center",va="center",fontsize=8)
plt.colorbar(label="Pearson r");plt.title("Numerical correlation matrix · selected sample")
save(4,"correlation_heatmap")
plt.figure();plt.hexbin(d.pred_popularity,d.popularity,gridsize=42,bins="log",mincnt=1,cmap="viridis")
plt.plot([0,100],[0,100],linestyle="--",color="gray")
plt.xlabel("In-sample fitted popularity");plt.ylabel("Observed popularity")
plt.title("Linear regression · in-sample actual vs fitted");plt.colorbar(label="Log count")
save(5,"fitted_vs_actual")
plt.figure()
plt.hist([d.loc[d.hit==0,"pred_hit"],d.loc[d.hit==1,"pred_hit"]],bins=40,density=True,alpha=.65,label=["Non-hit","Hit"])
plt.axvline(.5,linestyle="--",color="black",label="0.5 threshold")
plt.xlabel("In-sample fitted linear probability");plt.ylabel("Density")
plt.title("Linear probability model · fitted values by observed class");plt.legend()
save(6,"fitted_probabilities")
with zipfile.ZipFile(WEEKLY) as z:
    with z.open("musicoset_popularity/song_chart.csv") as f:chart=pd.read_csv(f,sep="\t")
chart["week"]=pd.to_datetime(chart["week"],errors="coerce")
chart=chart.sort_values(["song_id","week","rank_score"],ascending=[True,True,False]).drop_duplicates(["song_id","week"])
chart=chart.sort_values(["song_id","week"])
chart["first_week"]=chart.groupby("song_id")["week"].transform("min")
chart["week_offset"]=((chart.week-chart.first_week).dt.days//7).astype(int)
first=chart.loc[chart.week_offset==0,["song_id","first_week","rank_score"]].rename(columns={"rank_score":"debut_score"}).drop_duplicates("song_id")
future=chart[chart.week_offset.between(1,8)].groupby("song_id").agg(future_best=("rank_score","max"),weeks_charted_next8=("week_offset","nunique"))
traj=first.merge(future,on="song_id",how="left")
traj=traj[(traj.first_week>=pd.Timestamp("2010-01-01")) & (traj.first_week<=pd.Timestamp("2018-10-31"))].copy()
traj["weeks_charted_next8"]=traj.weeks_charted_next8.fillna(0)
traj["future_best"]=traj.future_best.fillna(0)
traj["top40_following8"]=(traj.future_best>=61).astype(int)
result["weekly_secondary"]={"n":int(len(traj)),"corr_debut_to_best_next8":float(traj.debut_score.corr(traj.future_best)),"corr_debut_to_top40_next8":float(traj.debut_score.corr(traj.top40_following8)),"next8_chart_weeks_counts":{str(k):int(v) for k,v in traj.weeks_charted_next8.value_counts().sort_index().items()},"note":"Missing chart week means not on Hot 100; no stream-count inference."}
plt.figure();weeks=traj.weeks_charted_next8.astype(int).value_counts().sort_index()
plt.bar(weeks.index,weeks.values)
plt.xlabel("Charted weeks during eight weeks following first appearance");plt.ylabel("Songs")
plt.title("How long did songs remain on the Hot 100? · 2010–2018")
save(7,"chart_longevity")
with open(TAB/"provisional_model_results.json","w") as f:json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))
