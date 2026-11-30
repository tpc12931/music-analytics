"""Reproduce the eight-week chart persistence secondary analysis.
Run: python scripts/reproduce_longevity.py
Set BUAN_DATA_DIR or BUAN_WEEKLY_ZIP. Uses weekly Billboard positions, NOT streams.
"""
from pathlib import Path
import os, zipfile, json
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
D = Path(os.environ.get("BUAN_DATA_DIR", ROOT / "data" / "raw"))
ZIP = Path(os.environ.get("BUAN_WEEKLY_ZIP", D / "musicoset_popularity.zip"))
if not ZIP.exists():
    raise FileNotFoundError(f"Download MusicOSet popularity archive, then set BUAN_WEEKLY_ZIP: {ZIP}")
with zipfile.ZipFile(ZIP) as z:
    with z.open("musicoset_popularity/song_chart.csv") as f:
        chart = pd.read_csv(f, sep="\t")
chart["week"] = pd.to_datetime(chart["week"], errors="coerce")
chart = chart.sort_values(["song_id","week","rank_score"],ascending=[True,True,False])
chart = chart.drop_duplicates(["song_id","week"])
chart = chart.sort_values(["song_id","week"])
chart["first_week"] = chart.groupby("song_id")["week"].transform("min")
chart["week_offset"] = ((chart.week-chart.first_week).dt.days // 7).astype(int)
first = chart.loc[chart.week_offset==0,["song_id","first_week","rank_score"]].rename(columns={"rank_score":"debut_score"}).drop_duplicates("song_id")
future = chart[chart.week_offset.between(1,8)].groupby("song_id").agg(
    future_best=("rank_score","max"), weeks_charted_next8=("week_offset","nunique"))
traj = first.merge(future,on="song_id",how="left")
traj = traj[(traj.first_week>=pd.Timestamp("2010-01-01")) & (traj.first_week<=pd.Timestamp("2018-10-31"))].copy()
traj["weeks_charted_next8"] = traj["weeks_charted_next8"].fillna(0)
traj["future_best"] = traj["future_best"].fillna(0)
traj["top40_following8"] = (traj.future_best>=61).astype(int)
result = {
 "n":int(len(traj)),
 "correlation_debut_score_to_best_next8":float(traj.debut_score.corr(traj.future_best)),
 "correlation_debut_score_to_top40_next8":float(traj.debut_score.corr(traj.top40_following8)),
 "next8_chart_weeks_counts":{str(k):int(v) for k,v in traj.weeks_charted_next8.value_counts().sort_index().items()},
 "interpretation":"Weekly chart appearances, not daily streams; no reappearance in an unlisted week is counted as not on Hot 100."
}
assert result["n"]==2479
assert int((traj.weeks_charted_next8==0).sum())==705
assert int((traj.weeks_charted_next8==8).sum())==1053
out=ROOT/"outputs"/"tables";out.mkdir(parents=True,exist_ok=True)
(out/"replicated_longevity.json").write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
