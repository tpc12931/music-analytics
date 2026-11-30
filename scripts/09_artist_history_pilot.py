"""Leak-aware artist-history vs audio-only pilot. Historical, in-sample BUAN 314 analysis.
Uses original MusicOSet artist_chart and song_chart, never 2019 artist popularity
or followers snapshot. Excludes hits whose recorded album release date is on/after
their first observed chart week. A 28-day buffer protects artist lookbacks.
Runs from repository with publisher ZIPs in data/raw or BUAN_DATA_DIR.
"""
from pathlib import Path
import json, os, zipfile
import numpy as np
import pandas as pd
import statsmodels.api as sm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
DATA=Path(os.environ.get("BUAN_DATA_DIR",ROOT/"data"/"raw"))
EXP=Path(os.environ.get("BUAN_EXPANDED_ZIP",DATA/"additional.zip"))
POP=Path(os.environ.get("BUAN_WEEKLY_ZIP",DATA/"musicoset_popularity.zip"))
OUT=ROOT/"outputs"/"tables";FIG=ROOT/"outputs"/"figures"
OUT.mkdir(parents=True,exist_ok=True);FIG.mkdir(parents=True,exist_ok=True)
AUDIO=["instrumentalness","loudness","energy","explicit_01","collab_01"]
ARTIST=["artist_log_weeks_3y","artist_chart_active_1y"]
PREDICTORS={"audio_only":AUDIO,"artist_history_only":ARTIST,"audio_and_artist":AUDIO+ARTIST}
needed=["song_id","id_artists","popularity","explicit","song_type","release_date","instrumentalness","loudness","energy"]
with zipfile.ZipFile(EXP) as z:
    with z.open("hits_dataset.csv") as f: hits=pd.read_csv(f,sep="\t",usecols=needed,low_memory=False)
    with z.open("nonhits_dataset.csv") as f: nonhits=pd.read_csv(f,sep="\t",usecols=needed,low_memory=False)
hits["hit"]=1;nonhits["hit"]=0
songs=pd.concat([hits,nonhits],ignore_index=True);del hits,nonhits
songs["primary_artist_id"]=songs.id_artists.str.extract(r"'([A-Za-z0-9]{22})'",expand=False)
songs["release_date"]=pd.to_datetime(songs.release_date,errors="coerce")
songs["release_year"]=songs.release_date.dt.year
for c in ["popularity","instrumentalness","loudness","energy"]:
    songs[c]=pd.to_numeric(songs[c],errors="coerce")
songs["explicit_01"]=songs.explicit.map({True:1,False:0,"True":1,"False":0})
songs["collab_01"]=(songs.song_type=="Collaboration").astype(int)
with zipfile.ZipFile(POP) as z:
    with z.open("musicoset_popularity/artist_chart.csv") as f:
        chart=pd.read_csv(f,sep="\t",usecols=["artist_id","week"])
    with z.open("musicoset_popularity/song_chart.csv") as f:
        song_chart=pd.read_csv(f,sep="\t",usecols=["song_id","week"])
chart["week"]=pd.to_datetime(chart.week,errors="coerce")
chart=chart.dropna(subset=["artist_id","week"]).sort_values(["artist_id","week"]).drop_duplicates(["artist_id","week"])
song_chart["week"]=pd.to_datetime(song_chart.week,errors="coerce")
first_week=song_chart.groupby("song_id",sort=False).week.min()
songs["first_chart_week"]=songs.song_id.map(first_week)
precharted=(songs.hit.eq(1)&songs.first_chart_week.notna()&(songs.first_chart_week<=songs.release_date))
songs["artist_weeks_prior_3y"]=np.zeros(len(songs),dtype=np.int32)
songs["artist_weeks_prior_1y"]=np.zeros(len(songs),dtype=np.int32)
weeks=chart.week.to_numpy(dtype="datetime64[D]")
positions=chart.groupby("artist_id",sort=False).indices
release=songs.release_date.to_numpy(dtype="datetime64[D]")
for artist,ix in songs.groupby("primary_artist_id",sort=False).indices.items():
    j=positions.get(artist)
    if j is None:continue
    dates=np.sort(weeks[j]);cutoff=release[ix]-np.timedelta64(28,"D")
    hi=np.searchsorted(dates,cutoff,side="left")
    lo1=np.searchsorted(dates,cutoff-np.timedelta64(365,"D"),side="left")
    lo3=np.searchsorted(dates,cutoff-np.timedelta64(365*3,"D"),side="left")
    songs.loc[ix,"artist_weeks_prior_1y"]=(hi-lo1).astype("int32")
    songs.loc[ix,"artist_weeks_prior_3y"]=(hi-lo3).astype("int32")
songs["artist_log_weeks_3y"]=np.log1p(songs.artist_weeks_prior_3y)
songs["artist_chart_active_1y"]=(songs.artist_weeks_prior_1y>0).astype(int)
valid=songs[songs.release_date.between("2010-01-01","2018-12-29")&
    (songs.hit.eq(0)|((songs.hit.eq(1))&(songs.first_chart_week>songs.release_date)))].copy()
valid=valid.dropna(subset=AUDIO+ARTIST+["hit","popularity","primary_artist_id","release_date"])
rng=np.random.RandomState(314);parts=[]
for year,h in valid[valid.hit==1].groupby("release_year",sort=True):
    pool=valid[(valid.hit==0)&(valid.release_year==year)]
    size=5*len(h);assert len(pool)>=size
    parts.extend([h,pool.iloc[rng.choice(len(pool),size=size,replace=False)]])
year_matched=pd.concat(parts,ignore_index=True)
# Same-artist diagnostic: only artists with five distinct non-hits per hit enter.
parts=[]
for artist,h in valid[valid.hit==1].groupby("primary_artist_id",sort=True):
    pool=valid[(valid.hit==0)&(valid.primary_artist_id==artist)]
    size=5*len(h)
    if len(pool)<size:continue
    parts.extend([h,pool.iloc[rng.choice(len(pool),size=size,replace=False)]])
within_artist=pd.concat(parts,ignore_index=True)
def evaluate(df,full=False):
    out={"n":int(len(df)),"hits":int(df.hit.sum()),"hit_share":float(df.hit.mean()),
         "unique_artists":int(df.primary_artist_id.nunique()),
         "fraction_with_prior_artist_chart":float((df.artist_weeks_prior_3y>0).mean()),
         "correlations_with_hit":{k:float(df[k].corr(df.hit)) for k in
             ["instrumentalness","loudness","artist_log_weeks_3y","artist_chart_active_1y"]}}
    # Fit the unsampled population too, to disclose how class rarity affects 0.5 hit classification.
    out["models"]={}
    for name,cols in PREDICTORS.items():
        X=sm.add_constant(df[cols],has_constant="add")
        out["models"][name]={}
        for outcome in ["hit","popularity"]:
            y=df[outcome]
            model=sm.OLS(y,X).fit();p=model.predict(X)
            row={"r2":float(model.rsquared),"rmse":float(np.sqrt(np.mean((p-y)**2))),
                "coefficients":{k:float(v) for k,v in model.params.items()}}
            if outcome=="hit":
                pred=p>=0.5
                row.update({"accuracy":float((pred==y).mean()),
                     "majority_baseline":float(max(y.mean(),1-y.mean())),
                     "recall":float(pred[y==1].mean()),
                     "true_positives":int(((pred==1)&(y==1)).sum()),
                     "predicted_hits":int(pred.sum()),
                     "outside_0_1":float(((p<0)|(p>1)).mean())})
            out["models"][name][outcome]=row
    return out
results={"source":"MusicOSet expanded + original artist_chart/song_chart, Zenodo 4904639",
         "population_rule":"2010-01-01 to 2018-12-29 source release dates; remove hits with first chart week <= release date",
         "artist_history_rule":"Artist chart weeks in prior 1/3 years, ending 28 days before the recorded release date",
         "number_of_hits_charted_before_or_on_recorded_release":int(precharted.sum()),
         "full_valid_cohort":evaluate(valid,full=True),
         "release_year_matched_5to1":evaluate(year_matched),
         "within_artist_matched_5to1":evaluate(within_artist),
         "warning":"In-sample OLS; 5:1 artificially increases hit prevalence; same-artist subgroup changes who is eligible. Do not call fitted scores calibrated population hit probabilities or validated release-day forecasts."}
(OUT/"artist_history_pilot_results.json").write_text(json.dumps(results,indent=2))
names=["audio_only","artist_history_only","audio_and_artist"]
labels=["Audio only","Artist history only","Audio + history"]
fig,ax=plt.subplots(figsize=(8.4,4.8))
vals=[results["release_year_matched_5to1"]["models"][k]["hit"]["r2"] for k in names]
ax.bar(labels,vals)
ax.set(ylabel="In-sample R-squared for historical hit label",
       title="Artist chart history explains additional variation in sampled hits",ylim=(0,.5))
for i,v in enumerate(vals):ax.text(i,v+.012,f"{v:.3f}",ha="center")
fig.tight_layout();fig.savefig(FIG/"09_artist_vs_song_hit_r2.png",dpi=170);plt.close(fig)
fig,ax=plt.subplots(figsize=(8.4,4.8))
for i,name in enumerate(["audio_only","audio_and_artist"]):
    vals=[results[k]["models"][name]["hit"]["recall"] for k in
          ["release_year_matched_5to1","within_artist_matched_5to1"]]
    x=np.arange(2)+(.29*(i-.5))
    ax.bar(x,vals,width=.29,label="Audio only" if i==0 else "Audio + artist")
ax.set_xticks([0,1],["Matched by year","Matched by same artist"])
ax.set(ylabel="In-sample share of hits found at 0.5",ylim=(0,.75),
       title="Improvement across artists disappears within the same artist")
ax.legend();fig.tight_layout()
fig.savefig(FIG/"10_artist_history_matching_sensitivity.png",dpi=170);plt.close(fig)
assert results["full_valid_cohort"]["n"]==592784
assert results["release_year_matched_5to1"]["n"]==9828
assert results["within_artist_matched_5to1"]["n"]==7560
print(json.dumps({"full":results["full_valid_cohort"],
   "year_matched_hit_models":{k:results["release_year_matched_5to1"]["models"][k]["hit"]
       for k in names}},indent=2))
