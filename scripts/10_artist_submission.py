#!/usr/bin/env python3
"""Rebuild the revised Artist vs. Song figures, statistics and webpage data.

Primary analytical cohort: original MusicOSet 2010-2018 releases whose hit label,
if any, has a first chart appearance *after* the stored release date.
No class balancing; two OLS models on exactly the same complete rows.

The historical Billboard-hit label is retained for descriptive sensitivity only;
final binary outcome is a transparent Spotify snapshot score >=20, chosen after
exploring thresholds. This is mechanically related to the numeric outcome and
is NOT a claim to forecast a chart hit or realtime virality.
"""
from pathlib import Path
import os, zipfile, json, hashlib, platform, sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from types import SimpleNamespace
from scipy.stats import t

ROOT=Path(__file__).resolve().parents[1]
DATA=Path(os.environ.get('BUAN_DATA_DIR', ROOT/'data'/'raw'))
EXP=Path(os.environ.get('BUAN_EXPANDED_ZIP', DATA/'additional.zip'))
POP=Path(os.environ.get('BUAN_WEEKLY_ZIP', DATA/'musicoset_popularity.zip'))
FIG=ROOT/'outputs'/'figures';TAB=ROOT/'outputs'/'tables'
FIG.mkdir(parents=True,exist_ok=True);TAB.mkdir(parents=True,exist_ok=True)
EXPECTED={'additional.zip':'88626a90c7f4bdf0cfdb6c39a2c2fd31',
          'musicoset_popularity.zip':'f14c16252f1cb3af49f5f8fad56deaaa'}
def md5(path):
    h=hashlib.md5()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(4*1024*1024),b''):h.update(chunk)
    return h.hexdigest()
for p in (EXP,POP):
    assert p.is_file(),f'Official MusicOSet source ZIP missing: {p}'
    assert md5(p)==EXPECTED[p.name],f'Official source MD5 does not match for {p.name}'

needed=['song_id','id_artists','popularity','explicit','song_type','release_date',
        'instrumentalness','loudness','energy','danceability','tempo','valence']
with zipfile.ZipFile(EXP) as z:
    with z.open('hits_dataset.csv') as f:hits=pd.read_csv(f,sep='\t',usecols=needed,low_memory=False)
    with z.open('nonhits_dataset.csv') as f:nonhits=pd.read_csv(f,sep='\t',usecols=needed,low_memory=False)
assert (len(hits),len(nonhits))==(11959,899068)
hits['hit']=1;nonhits['hit']=0
songs=pd.concat([hits,nonhits],ignore_index=True);del hits,nonhits
songs['primary_artist_id']=songs.id_artists.str.extract(r"'([A-Za-z0-9]{22})'",expand=False)
songs['release_date']=pd.to_datetime(songs.release_date,errors='coerce')
songs['release_year']=songs.release_date.dt.year
for c in ['popularity','instrumentalness','loudness','energy','danceability','tempo','valence']:
    songs[c]=pd.to_numeric(songs[c],errors='coerce')
songs['explicit_01']=songs.explicit.map({True:1,False:0,'True':1,'False':0})
songs['collab_01']=(songs.song_type=='Collaboration').astype('int8')

with zipfile.ZipFile(POP) as z:
    with z.open('musicoset_popularity/artist_chart.csv') as f:ach=pd.read_csv(f,sep='\t',usecols=['artist_id','week'])
    with z.open('musicoset_popularity/song_chart.csv') as f:sch=pd.read_csv(f,sep='\t',usecols=['song_id','week'])
ach['week']=pd.to_datetime(ach.week,errors='coerce')
ach=ach.dropna(subset=['artist_id','week']).drop_duplicates(['artist_id','week']).sort_values(['artist_id','week'])
sch['week']=pd.to_datetime(sch.week,errors='coerce')
first_week=sch.groupby('song_id',sort=False).week.min();songs['first_chart_week']=songs.song_id.map(first_week)
pre_chart=(songs.hit.eq(1)&songs.first_chart_week.notna()&(songs.first_chart_week<=songs.release_date))

songs['artist_weeks_prior_3y']=np.zeros(len(songs),dtype=np.int32)
songs['artist_weeks_prior_1y']=np.zeros(len(songs),dtype=np.int32)
all_weeks=ach.week.to_numpy(dtype='datetime64[D]')
positions=ach.groupby('artist_id',sort=False).indices
release=songs.release_date.to_numpy(dtype='datetime64[D]')
for artist,idx in songs.groupby('primary_artist_id',sort=False).indices.items():
    j=positions.get(artist)
    if j is None:continue
    dates=np.sort(all_weeks[j]);cut=release[idx]-np.timedelta64(28,'D')
    hi=np.searchsorted(dates,cut,side='left')
    lo1=np.searchsorted(dates,cut-np.timedelta64(365,'D'),side='left')
    lo3=np.searchsorted(dates,cut-np.timedelta64(1095,'D'),side='left')
    songs.loc[idx,'artist_weeks_prior_1y']=(hi-lo1).astype(np.int32)
    songs.loc[idx,'artist_weeks_prior_3y']=(hi-lo3).astype(np.int32)
songs['artist_log_weeks_3y']=np.log1p(songs.artist_weeks_prior_3y)
songs['artist_chart_active_1y']=(songs.artist_weeks_prior_1y>0).astype('int8')

AUDIO=['instrumentalness','loudness','energy','explicit_01','collab_01']
ARTIST=['artist_log_weeks_3y','artist_chart_active_1y']
PRED=AUDIO+ARTIST
in_window=songs.release_date.between('2010-01-01','2018-12-29')
chronology=(songs.hit.eq(0)|(songs.first_chart_week>songs.release_date))
prior_filter=int((in_window&chronology).sum())
valid=songs[in_window&chronology].dropna(subset=PRED+['popularity','primary_artist_id']).copy()
assert len(valid)==592784,('Unexpected row count',len(valid))
assert valid.hit.sum()==1638
valid['popular20']=(valid.popularity>=20).astype('int8')
# Course Part 5: persist a reproducible, analysis-ready intermediate. This
# publisher-derived row-level table is deliberately not committed to public GitHub.
PROCESSED=ROOT/'data'/'processed'
PROCESSED.mkdir(parents=True,exist_ok=True)
PROCESSED_COLS=['song_id','primary_artist_id','release_date','popularity',
                'popular20','hit']+PRED+['artist_weeks_prior_3y','artist_weeks_prior_1y']
valid[PROCESSED_COLS].to_csv(PROCESSED/'song_model_2010_2018.csv.gz',
                             index=False,compression={'method':'gzip','mtime':0})
def design(cols):
    x=valid[cols].astype(float).copy()
    x.insert(0,'const',1.)
    return x
X=design(PRED)
Xaudio=design(AUDIO)
OUTCOMES={'popularity':'Spotify popularity (0–100 snapshot)',
          'popular20':'Spotify popularity >=20 at the snapshot'}

def fit(y,x):
    a=x.to_numpy()
    beta,_,rank,_=np.linalg.lstsq(a,y.to_numpy(dtype=float),rcond=None)
    assert rank==len(beta)
    pred=pd.Series(a@beta,index=y.index)
    rss=((pred-y)**2).sum()
    df=len(y)-rank
    se=np.sqrt(np.diag(np.linalg.inv(a.T@a))*rss/df)
    f=SimpleNamespace(params=pd.Series(beta,index=x.columns),rsquared=1-rss/((y-y.mean())**2).sum(),pvalues=pd.Series(2*t.sf(abs(beta/se),df),index=x.columns))
    row={'n':int(len(y)),'r2':float(f.rsquared),'rmse':float(np.sqrt(np.mean((pred-y)**2))),
         'coefficients':{k:float(v) for k,v in f.params.items()},
         'p_values':{k:float(v) for k,v in f.pvalues.items()}}
    return f,pred,row
fpop,pop_pred,main_num=fit(valid.popularity,X)
fbinary,bin_pred,main_bin=fit(valid.popular20,X)
faudio,pop_audio,base_num=fit(valid.popularity,Xaudio)
faudio_bin,bin_audio,base_bin=fit(valid.popular20,Xaudio)
fhit,hit_pred,hit_sensitivity=fit(valid.hit,X)
fhit_audio,_,hit_audio_sensitivity=fit(valid.hit,Xaudio)

def binary_diagnostics(row,pred,y):
    cls=(pred>=0.5);yes=(y==1)
    row.update({'prevalence':float(yes.mean()),'accuracy':float(np.mean(cls==yes)),
        'majority_baseline':float(max(yes.mean(),1-yes.mean())),
        'precision':float(np.mean(yes[cls])) if cls.any() else None,
        'recall':float(np.mean(cls[yes])) if yes.any() else None,
        'confusion':{'TN':int(np.sum(~cls&~yes)),'FP':int(np.sum(cls&~yes)),
                     'FN':int(np.sum(~cls&yes)),'TP':int(np.sum(cls&yes))},
        'predicted_below_zero':int(np.sum(pred<0)),'predicted_above_one':int(np.sum(pred>1)),
        'outside_0_1_share':float(np.mean((pred<0)|(pred>1)))})
for row,p,y in [(main_bin,bin_pred,valid.popular20),(base_bin,bin_audio,valid.popular20),
                (hit_sensitivity,hit_pred,valid.hit)]:binary_diagnostics(row,p,y)

threshold_sensitivity=[]
for threshold in (20,25,30,35,40,45,50):
    y=(valid.popularity>=threshold).astype('int8')
    f,p,row=fit(y,X)
    binary_diagnostics(row,p,y)
    threshold_sensitivity.append({'threshold':threshold,'n':len(y),
        'prevalence':row['prevalence'],'r_with_artist_chart_history':float(y.corr(valid.artist_log_weeks_3y)),
        'r2':row['r2'],'tp':row['confusion']['TP'],'fp':row['confusion']['FP']})

# Three operational examples. All predictor values are in the source's observed ranges.
med=valid[['instrumentalness','loudness','energy']].median().to_dict()
scenarios=[('No prior weeks',0,0,0,0,0),('12 weeks, active last year',12,1,0,0,0),('100 weeks, active last year',100,1,0,0,0)]
scenario_rows=[]
for name,weeks,recent,explicit,collab,energy_delta in scenarios:
    row={'const':1,'instrumentalness':float(med['instrumentalness']),
         'loudness':float(med['loudness']),'energy':float(np.clip(med['energy']+energy_delta*.05,0,1)),
         'explicit_01':explicit,'collab_01':collab,
         'artist_log_weeks_3y':float(np.log1p(weeks)),'artist_chart_active_1y':recent}
    scenario_rows.append({'case':name,'artist_chart_weeks_previous_3y':weeks,
        'assumed_recent_artist_chart_activity':recent,'feature_values':{k:row[k] for k in PRED},
        'fitted_popularity':float(sum(fpop.params[k]*row[k] for k in fpop.params.index)),
        'fitted_popular20_linear_probability':float(sum(fbinary.params[k]*row[k] for k in fbinary.params.index))})

# Exploratory source aggregates. These same arrays power the eight HTML visualizations.
PALETTE={'established':'#16708a','new':'#d55e00','secondary':'#009e73','ink':'#183146'}
plt.rcParams.update({'font.size':10.5,'axes.spines.top':False,'axes.spines.right':False,
                     'figure.figsize':(9.0,5.5),'savefig.facecolor':'white'})

# Histograms use density, not arbitrary total/relative sample comparisons.
E=np.arange(0,106,5);hists={}
for flag in [0,1]:
    values=valid.loc[valid.artist_chart_active_1y==flag,'popularity']
    counts,_=np.histogram(values,bins=E)
    hists[str(flag)]={'n':len(values),'counts':counts.astype(int).tolist(),
        'density':(counts/(max(len(values),1)*5)).tolist(),
        'mean':float(values.mean()),'median':float(values.median())}

sample=valid.sample(n=2200,random_state=314)
scatter=sample[['artist_log_weeks_3y','popularity','explicit_01','collab_01','hit','artist_chart_active_1y']].round(4).to_dict(orient='records')
groups=[]
for activity in [0,1]:
 for collaboration in [0,1]:
    z=valid[(valid.artist_chart_active_1y==activity)&(valid.collab_01==collaboration)].popularity
    q=z.quantile([.05,.25,.5,.75,.95])
    groups.append({'artist_active':activity,'collaboration':collaboration,'n':int(len(z)),
      'mean':float(z.mean()),'q05':float(q.loc[.05]),'q25':float(q.loc[.25]),
      'q50':float(q.loc[.5]),'q75':float(q.loc[.75]),'q95':float(q.loc[.95])})

corr_fields=['popularity','popular20','hit','instrumentalness','loudness','energy','explicit_01',
             'collab_01','artist_log_weeks_3y','artist_chart_active_1y']
corr_fields+=['artist_weeks_prior_3y','artist_weeks_prior_1y']
assert set(corr_fields)==set(valid[PROCESSED_COLS].select_dtypes(include='number').columns)
corr=valid[corr_fields].corr()
corr_labels=['Spotify score','Score ≥20','Billboard hit','Instrumentalness','Loudness (dB)','Energy','Explicit','Collaboration','Log history','Active last year','Weeks (3 yr)','Weeks (1 yr)']


def density_matrix(x,y,xbins,ybins):
    m,x_e,y_e=np.histogram2d(x,y,bins=[xbins,ybins]);return {'counts':m.astype(int).T.tolist(),
        'x_edges':x_e.tolist(),'y_edges':y_e.tolist(),'n':int(len(x))}
fit_density=density_matrix(pop_pred.to_numpy(),valid.popularity.to_numpy(),np.arange(-35,116,5),np.arange(0,106,5))
residual=valid.popularity.to_numpy()-pop_pred.to_numpy()
resid_density=density_matrix(pop_pred.to_numpy(),residual,np.arange(-35,116,5),np.arange(-80,106,5))
prob_edges=np.arange(np.floor(bin_pred.min()*40),np.ceil(bin_pred.max()*40)+1)/40
probhist={}
for flag in [0,1]:
    vals=bin_pred.to_numpy()[valid.popular20.to_numpy()==flag]
    c,_=np.histogram(vals,bins=prob_edges)
    assert c.sum()==len(vals)
    probhist[str(flag)]={'n':len(vals),'counts':c.astype(int).tolist()}

edges=[-1,0,12,52,104,10000]
labels=['No prior weeks','1–12 weeks','13–52 weeks','53–104 weeks','105+ weeks']
valid['history_bucket']=pd.cut(valid.artist_weeks_prior_3y,bins=edges,labels=labels)
buckets=[]
for key,g in valid.groupby('history_bucket',observed=True):
    buckets.append({'label':str(key),'n':int(len(g)),'mean_popularity':float(g.popularity.mean()),
        'popular20_rate':float(g.popular20.mean()),'hit_rate':float(g.hit.mean()),
        'prior_chart_rate_1y':float(g.artist_chart_active_1y.mean())})
explorer=[]
for activity in [-1,0,1]:
 for flag in [-1,0,1]:
    g=valid[(valid.artist_chart_active_1y==activity) | (activity==-1)]
    if flag!=-1:g=g[g.collab_01==flag]
    c,_=np.histogram(g.popularity,bins=E)
    explorer.append({'history':activity,'collab':flag,'n':int(len(g)),
                     'mean':float(g.popularity.mean()),'popular20_rate':float(g.popular20.mean()),
                     'counts':c.astype(int).tolist()})

results={
 'research_question':'Does artist history explain later Spotify popularity beyond song characteristics?',
 'data':'Silva, Mota & Moro, MusicOSet v2, Zenodo 4904639',
 'cohort':'Songs with stored release dates in 2010–2018; exclude hits charting on or before stored release date; source nonhits are tracks by artists with hits',
 'original_expanded':{'hits':11959,'nonhits':899068,'all':911027},
 'chronology_screen':{'hits_with_chart_date_on_or_before_stored_release':int(pre_chart.sum()),
     'rows_in_window_and_chronology_eligible_before_feature_cleaning':prior_filter,
     'rows_after_complete_case_cleaning':int(len(valid)),
     'removed_due_to_missing_predictors_or_artist_id_after_chronology':int(prior_filter-len(valid))},
 'models_n':int(len(valid)),'hit_n':int(valid.hit.sum()),
 'popular20_n':int(valid.popular20.sum()),'popular20_share':float(valid.popular20.mean()),
 'r_artist_with_popularity':float(valid.artist_log_weeks_3y.corr(valid.popularity)),
 'r_artist_with_popular20':float(valid.artist_log_weeks_3y.corr(valid.popular20)),
 'r_artist_with_billboard_hit':float(valid.artist_log_weeks_3y.corr(valid.hit)),
 'correlation_rough_significance_threshold':float(2/np.sqrt(len(valid))),
 'threshold_definition':'Spotify snapshot popularity >=20. Exploratory threshold (top approximately 11% of this cohort); derived from same measure as numeric target, so findings are not independent.',
 'features':PRED,'numeric_outcome':OUTCOMES['popularity'],'binary_outcome':OUTCOMES['popular20'],
 'numeric_ols':main_num,'binary_lpm':main_bin,'audio_only_numeric_ols':base_num,
 'audio_only_binary_lpm':base_bin,'original_billboard_hit_lpm_diagnostic_only':hit_sensitivity,
 'audio_only_billboard_hit_r2':hit_audio_sensitivity['r2'],
 'threshold_sensitivity':threshold_sensitivity,'scenarios':scenario_rows,
 'groups':groups,'history_buckets':buckets,
 'caveats':['retrospective in-sample OLS only; no train/test','no causality',
            'Spotify score is a post-release, collection-time snapshot',
            'binary target is a thresholded version of numeric popularity',
            'artist prior chart history is derived from source Billboard records ending 28 days before stored release',
            'stored release dates can represent later reissues and necessitate chronology screen',
            'source non-hit tracks are not representative of all released music',
            'artist history supports across-artist explanations; within-artist earlier pilot showed little incremental benefit']}
(TAB/'artist_submission_results.json').write_text(json.dumps(results,indent=2))

visual={'labels':corr_labels,'source':'MusicOSet v2, release-chronology-screened cohort','n':len(valid),
    'palette':PALETTE,'bin_edges_popularity':E.tolist(),'popularity_histograms':hists,
    'scatter_sample':scatter,'boxplot_groups':groups,
    'correlation_fields':corr_fields,'correlation':np.round(corr.values,5).tolist(),
    'actual_vs_fitted':fit_density,'residual_vs_fitted':resid_density,
    'probability_edges':prob_edges.tolist(),'probability_histograms':probhist,
    'history_buckets':buckets,'explorer':explorer,'statistics':{
     'n':len(valid),'popularity_r2':main_num['r2'],'popularity_rmse':main_num['rmse'],
     'audio_only_popularity_r2':base_num['r2'],'binary_r2':main_bin['r2'],
     'binary_accuracy':main_bin['accuracy'],'binary_base':main_bin['majority_baseline'],
     'binary_recall':main_bin['recall'],'artist_pop_correlation':results['r_artist_with_popularity'],
     'artist_pop20_correlation':results['r_artist_with_popular20']}}
(TAB/'artist_visual_data.json').write_text(json.dumps(visual,separators=(',',':')))

# Figure standards: titles assert findings, axes use units, source and n in *every* caption.
SOURCE=f"MusicOSet v2, 2010–2018 chronology-screened | n={len(valid):,} songs"
def finish(name,fig=None,caption=SOURCE):
    if fig is None:fig=plt.gcf()
    fig.text(.5,.012,caption,ha='center',fontsize=8.5,color='#425563')
    fig.tight_layout(rect=[0,.06,1,.98]);fig.savefig(FIG/name,dpi=160,bbox_inches='tight');plt.close(fig)

# 11 histogram
fig,ax=plt.subplots()
ax.stairs(hists['0']['density'],E,fill=True,alpha=.42,label=f"No chart in prior year (n={hists['0']['n']:,})",color=PALETTE['new'])
ax.stairs(hists['1']['density'],E,fill=True,alpha=.42,label=f"Artist charted in prior year (n={hists['1']['n']:,})",color=PALETTE['established'])
ax.set(xlabel='Spotify popularity score (0–100, later snapshot)',ylabel='Density per score point',title='Previously charting artists have higher later popularity')
ax.legend(frameon=False,fontsize=9);finish('11_artist_popularity_distribution.png',fig)

# 12 scatter from fixed random sample, color explicit, marker collab
fig,ax=plt.subplots()
for explicit in [0,1]:
 for collab in [0,1]:
    z=sample[(sample.explicit_01==explicit)&(sample.collab_01==collab)]
    ax.scatter(z.artist_log_weeks_3y,z.popularity,s=16,alpha=.43,
        c=PALETTE['established'] if explicit else PALETTE['new'],marker='s' if collab else 'o',
        label=f"{'Explicit' if explicit else 'Not explicit'} / {'collaboration' if collab else 'solo'}")
ax.set(xlabel='ln(1 + previous artist-chart weeks in three years)',ylabel='Spotify popularity (0–100 snapshot)',
 title='Artist history relates to popularity across song types')
ax.legend(frameon=False,ncol=2,fontsize=8);finish('12_artist_history_scatter.png',fig,
 caption=f"MusicOSet v2 | deterministic plot sample n={len(sample):,} of {len(valid):,} model rows")

# 13 boxplot for full data in 4 categories
fig,ax=plt.subplots()
stats=[]
for v in groups:
 stats.append({'label':('Prior chart' if v['artist_active'] else 'No recent chart')+'\n'+('Collab' if v['collaboration'] else 'Solo'),
 'whislo':v['q05'],'q1':v['q25'],'med':v['q50'],'q3':v['q75'],'whishi':v['q95'], 'fliers':[]})
ax.bxp(stats,showfliers=False,patch_artist=True,boxprops={'facecolor':'#dce9ee','edgecolor':PALETTE['established']},
 medianprops={'color':PALETTE['new'],'linewidth':2})
ax.set(ylabel='Spotify popularity (0–100 snapshot)',title='Artist chart activity separates popularity within solo and collaborative tracks')
finish('13_popularity_by_artist_and_collab.png',fig)

# 14 Pearson heatmap: all main numeric and 0/1 targets
fig,ax=plt.subplots(figsize=(9.3,7.1))
im=ax.imshow(corr,vmin=-1,vmax=1,cmap=matplotlib.colors.LinearSegmentedColormap.from_list('signed',['#d55e00','white','#16708a']));ax.set_xticks(range(len(corr_fields)),corr_labels,rotation=43,ha='right',fontsize=8)
ax.set_yticks(range(len(corr_fields)),corr_labels,fontsize=8)
for i in range(len(corr_fields)):
 for j in range(len(corr_fields)):
    ax.text(j,i,f'{corr.iloc[i,j]:.2f}',ha='center',va='center',fontsize=7,
        color='white' if abs(corr.iloc[i,j])>.68 else '#183146')
fig.colorbar(im,ax=ax,label='Pearson r',shrink=.77)
ax.set_title('Artist history correlates more with later popularity than with Billboard entry')
finish('14_artist_correlation_heatmap.png',fig)

# 15 actual vs fitted: same gridded 2D density shown by native HTML SVG.
from matplotlib.colors import LogNorm
fig,ax=plt.subplots()
hb=ax.pcolormesh(fit_density['x_edges'],fit_density['y_edges'],
    np.ma.masked_equal(np.array(fit_density['counts']),0),norm=LogNorm(vmin=1),cmap=matplotlib.colors.LinearSegmentedColormap.from_list('density',['#eaf2f4','#16708a']),shading='flat')
ax.plot([0,100],[0,100],'--',color=PALETTE['new'],linewidth=1)
fig.colorbar(hb,ax=ax,label='Number of songs per grid cell (log scale)')
ax.set(xlabel='In-sample OLS fitted Spotify popularity',ylabel='Observed Spotify popularity',
       title=f"Combined model explains {main_num['r2']:.1%} of popularity variation",xlim=(-30,110),ylim=(0,105))
finish('15_artist_popularity_actual_vs_fitted.png',fig)

# 16 residuals vs fitted: same 2D density bins in the HTML report.
fig,ax=plt.subplots()
hb=ax.pcolormesh(resid_density['x_edges'],resid_density['y_edges'],
    np.ma.masked_equal(np.array(resid_density['counts']),0),norm=LogNorm(vmin=1),cmap=matplotlib.colors.LinearSegmentedColormap.from_list('density',['#eaf2f4','#16708a']),shading='flat')
ax.axhline(0,color=PALETTE['new'],linestyle='--',linewidth=1)
fig.colorbar(hb,ax=ax,label='Number of songs per grid cell (log scale)')
ax.set(xlabel='In-sample OLS fitted Spotify popularity',ylabel='Residual (observed minus fitted, score points)',
 title='Large residuals remain despite adding artist chart history',xlim=(-30,110),ylim=(-80,100))
finish('16_artist_popularity_residuals.png',fig)

# 17 fitted binary-score distributions, by actual class
fig,ax=plt.subplots()
for flag,color,name in [(0,PALETTE['new'],'Below 20'),(1,PALETTE['established'],'At least 20')]:
    v=bin_pred[valid.popular20==flag]
    ax.hist(v,bins=prob_edges,alpha=.53,density=True,color=color,label=f'{name} (n={len(v):,})')
ax.axvline(.5,color=PALETTE['ink'],linestyle='--',label='0.5 classification cutoff')
ax.set(xlabel='In-sample fitted linear probability (unbounded)',ylabel='Density',
 title=f"Classification accuracy narrowly exceeds the {main_bin['majority_baseline']:.1%} baseline")
ax.legend(frameon=False);finish('17_artist_popular20_probability_distribution.png',fig)

# 18 recent historical artist activity vs later >=20 share
fig,ax=plt.subplots(figsize=(9.3,5.4))
vals=[100*v['popular20_rate'] for v in buckets]
ax.bar(np.arange(len(buckets)),vals,color=PALETTE['established'])
ax.set_xticks(np.arange(len(buckets)),[v['label'] for v in buckets],rotation=16,ha='right')
ax.set(ylabel='Share of songs with Spotify popularity ≥20 (%)',
       title='More past chart weeks correspond to higher later-popularity rates')
for i,v in enumerate(buckets):ax.text(i,vals[i]+.5,f"{vals[i]:.1f}%\nn={v['n']:,}",ha='center',fontsize=8)
ax.set_ylim(0,max(vals)*1.26);finish('18_artist_history_bucket_rates.png',fig)

# Make final row-alignment / plausible range checks automatically reproducible
assert len(valid)==main_num['n']==main_bin['n']
assert results['r_artist_with_popular20']>.2
assert main_bin['confusion']['TP']>0
assert abs(sum(main_bin['confusion'].values())-len(valid))<1
assert len(groups)==4 and len(buckets)==5
assert len(list(FIG.glob('1[1-8]_*.png')))==8
print(json.dumps({'n':len(valid),'hits':int(valid.hit.sum()),'popular20':int(valid.popular20.sum()),
 'pop_r2':main_num['r2'],'pop_audio_r2':base_num['r2'],'binary_r2':main_bin['r2'],
 'binary_accuracy':main_bin['accuracy'],'binary_base':main_bin['majority_baseline'],
 'binary_confusion':main_bin['confusion'],'artist_pop20_r':results['r_artist_with_popular20'],
 'figure_count':8},indent=2))
