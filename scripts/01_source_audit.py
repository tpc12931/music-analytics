"""Audit original MusicOSet ZIP provenance and basic table structure.
Does not modify source archives or upload their contents.
"""
from pathlib import Path
import os,hashlib,zipfile,json
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
DATA=Path(os.environ.get("BUAN_DATA_DIR",ROOT/"data"/"raw"))
EXP=Path(os.environ.get("BUAN_EXPANDED_ZIP",DATA/"additional.zip"))
WEEK=Path(os.environ.get("BUAN_WEEKLY_ZIP",DATA/"musicoset_popularity.zip"))
expected={EXP:"88626a90c7f4bdf0cfdb6c39a2c2fd31",WEEK:"f14c16252f1cb3af49f5f8fad56deaaa"}
def md5(p):
    h=hashlib.md5()
    with p.open("rb") as f:
        for chunk in iter(lambda:f.read(4*1024*1024),b""):h.update(chunk)
    return h.hexdigest()
for p,digest in expected.items():
    assert p.is_file(),f"Missing source ZIP: {p}"
    actual=md5(p)
    assert actual==digest,f"Source checksum differs for {p.name}: {actual}"
result={"source":"MusicOSet, Zenodo record 4904639","publisher_checksums_verified":True,"expanded":{},"weekly":{}}
with zipfile.ZipFile(EXP) as z:
    ids=[]
    for name,label in [("hits_dataset.csv","hits"),("nonhits_dataset.csv","nonhits")]:
        with z.open(name) as f:d=pd.read_csv(f,sep="\t",low_memory=False)
        assert "song_id" in d and "popularity" in d
        ids.append(set(d.song_id))
        result["expanded"][label]={"rows":int(len(d)),"columns":len(d.columns),
            "unique_song_ids":int(d.song_id.nunique()),
            "missing_popularity":int(d.popularity.isna().sum()),
            "column_names":list(d.columns)}
    result["expanded"]["overlapping_song_ids"]=len(ids[0]&ids[1])
with zipfile.ZipFile(WEEK) as z:
    with z.open("musicoset_popularity/song_chart.csv") as f:c=pd.read_csv(f,sep="\t")
    result["weekly"]={"chart_records":int(len(c)),
       "duplicate_song_weeks":int(c.duplicated(["song_id","week"]).sum()),
       "unique_song_ids":int(c.song_id.nunique())}
assert result["expanded"]["hits"]["rows"]==11959
assert result["expanded"]["nonhits"]["rows"]==899068
assert result["expanded"]["overlapping_song_ids"]==0
out=ROOT/"outputs"/"tables";out.mkdir(parents=True,exist_ok=True)
(out/"source_audit.json").write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
