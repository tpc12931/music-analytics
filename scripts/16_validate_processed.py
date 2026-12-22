#!/usr/bin/env python3
"""BUAN 314 Part 5: validate the cleaned, analysis-ready song file without modifying it."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
PATH=ROOT/'data'/'processed'/'song_model_2010_2018.csv.gz'
STATS=ROOT/'outputs'/'tables'/'artist_submission_results.json'
assert PATH.is_file(),f'Missing processed data. Run scripts/10_artist_submission.py: {PATH}'
df=pd.read_csv(PATH,parse_dates=['release_date'],compression='gzip')
s=json.loads(STATS.read_text())
NUM=['popularity','instrumentalness','loudness','energy','artist_log_weeks_3y']
FLAGS=['popular20','hit','explicit_01','collab_01','artist_chart_active_1y']
IDS=['song_id','primary_artist_id','release_date']
COUNTS=['artist_weeks_prior_3y','artist_weeks_prior_1y']
expected=IDS+['popularity','popular20','hit','instrumentalness','loudness','energy',
          'explicit_01','collab_01','artist_log_weeks_3y','artist_chart_active_1y']+COUNTS
assert df.columns.tolist()==expected,(df.columns.tolist(),expected)
assert len(df)==s['models_n']==592784
assert df.song_id.is_unique,'Song identifier not unique'
assert not df[expected].isna().any().any(),'Unexpected missing values'
assert df.release_date.between('2010-01-01','2018-12-29').all()
assert df[FLAGS].apply(lambda c:c.isin((0,1)).all()).all(),'Unknown flag value'
assert df[COUNTS].ge(0).all().all(),'Negative prior chart weeks'
assert df[['instrumentalness','energy']].ge(0).all().all()
assert df[['instrumentalness','energy']].le(1).all().all()
assert df.popularity.between(0,100).all()
assert np.allclose(df.artist_log_weeks_3y,np.log1p(df.artist_weeks_prior_3y),atol=1e-12)
assert (df.artist_chart_active_1y==(df.artist_weeks_prior_1y>0)).all()
assert (df.popular20==(df.popularity>=20)).all()
assert int(df.popular20.sum())==s['popular20_n']==66399
assert int(df.hit.sum())==s['hit_n']==1638
assert abs(df.popularity.corr(df.artist_log_weeks_3y)-s['r_artist_with_popularity'])<1e-10
assert abs(df.popular20.corr(df.artist_log_weeks_3y)-s['r_artist_with_popular20'])<1e-10
assert s['chronology_screen']['rows_in_window_and_chronology_eligible_before_feature_cleaning']-s['chronology_screen']['removed_due_to_missing_predictors_or_artist_id_after_chronology']==len(df)
print(json.dumps({'status':'PASS','processed_file':str(PATH.relative_to(ROOT)),
 'rows':len(df),'columns':len(expected),'unique_song_ids':True,
 'missing_required':0,'numeric_and_binary_ranges':'PASS','row_accounting':'PASS'},indent=2))
