"""Write numeric summary tables supporting all 12 descriptive exploration questions.

Does NOT fabricate prior student expectations: those require an authentic dated record.
"""
from pathlib import Path
import json,csv
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'outputs'/'tables'/'eda';OUT.mkdir(parents=True,exist_ok=True)
r=json.loads((ROOT/'outputs/tables/artist_submission_results.json').read_text())
v=json.loads((ROOT/'outputs/tables/artist_visual_data.json').read_text())
def put(name,rows):
 assert rows
 keys=list(rows[0]);p=OUT/f'{name}.csv'
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
 print(name,len(rows))
N=r['models_n'];h=v['popularity_histograms'];total=sum(h[str(k)]['n']*h[str(k)]['mean'] for k in [0,1])/N
put('01_overall_popularity',[{'measure':'mean_popularity','value':total,'n':N},
 {'measure':'share_at_least_20','value':r['popular20_share'],'n':N},
 {'measure':'billboard_hit_share_diagnostic','value':r['hit_n']/N,'n':N}])
put('02_recent_chart_activity',[{'chart_active_prior_year':i,'n':h[str(i)]['n'],'mean':h[str(i)]['mean'],'median':h[str(i)]['median']} for i in [0,1]])
put('03_correlations_with_popularity',[{'predictor':key,'pearson_r':v['correlation'][v['correlation_fields'].index(key)][0],'n':N} for key in r['features']])
put('04_recent_chart_by_collaboration',[{'chart_active_prior_year':g['artist_active'],'collaboration':g['collaboration'],'n':g['n'],'mean_popularity':g['mean'],'median':g['q50'],'q25':g['q25'],'q75':g['q75']} for g in v['boxplot_groups']])
put('05_scatter_supplement_sample',[{'explicit':i,'collaboration':j,'n':sum(z['explicit_01']==i and z['collab_01']==j for z in v['scatter_sample'])} for i in [0,1] for j in [0,1]])
put('06_full_correlation_heatmap',[{'row':x,'column':y,'pearson_r':v['correlation'][i][j],'n':N} for i,x in enumerate(v['correlation_fields']) for j,y in enumerate(v['correlation_fields'])])
put('07_original_billboard_by_artist_history',[{'history_bucket':b['label'],'n':b['n'],'billboard_hit_rate':b['hit_rate']} for b in v['history_buckets']])
put('08_threshold_popularity_by_artist_history',[{'history_bucket':b['label'],'n':b['n'],'score_at_least_20_rate':b['popular20_rate'],'mean_popularity':b['mean_popularity']} for b in v['history_buckets']])
put('09_numeric_model_fit',[{'model':'audio_only','n':N,'r2':r['audio_only_numeric_ols']['r2'],'rmse':r['audio_only_numeric_ols']['rmse']},
 {'model':'audio_and_history','n':N,'r2':r['numeric_ols']['r2'],'rmse':r['numeric_ols']['rmse']}])
put('10_binary_confusion',[{'actual':a,'predicted':p,'count':r['binary_lpm']['confusion'][key]} for key,a,p in [('TN',0,0),('FP',0,1),('FN',1,0),('TP',1,1)]])
put('11_linear_probability_limits',[{'metric':k,'value':r['binary_lpm'][k],'n':N} for k in ['predicted_below_zero','predicted_above_one','outside_0_1_share','recall','precision']])
put('12_threshold_sensitivity',[{'threshold':x['threshold'],'n':x['n'],'prevalence':x['prevalence'],'r_with_artist_history':x['r_with_artist_chart_history'],'r2':x['r2'],'true_positives':x['tp'],'false_positives':x['fp']} for x in r['threshold_sensitivity']])
import pandas as pd,numpy as np
df=pd.read_csv(ROOT/'data/processed/song_model_2010_2018.csv.gz')
num=df.select_dtypes('number')
assert len(num.columns)==12
stats=num.describe(percentiles=[.01,.25,.5,.75,.99]).T
stats['missing_pct']=num.isna().mean()*100
stats['skewness']=num.skew()
stats['outside_1.5_IQR']=((num<stats['25%']-1.5*(stats['75%']-stats['25%']))|(num>stats['75%']+1.5*(stats['75%']-stats['25%']))).sum()
stats.to_csv(OUT/'13_descriptive_statistics.csv',index_label='variable')
yr=df.groupby(df.release_date.str[:4]).agg(n=('song_id','size'),mean=('popularity','mean'),median=('popularity','median'),share_ge20=('popular20','mean'))
yr.to_csv(OUT/'14_release_year.csv',index_label='year')
grp=df.groupby(['artist_chart_active_1y','collab_01','explicit_01']).agg(n=('song_id','size'),positives=('popular20','sum'),rate=('popular20','mean'))
grp.to_csv(OUT/'15_category_rates.csv')
corr=num.corr()
pairs=sorted([(x,y,corr.loc[x,y]) for i,x in enumerate(num) for y in num.columns[:i] if abs(corr.loc[x,y])>=.2],key=lambda a:-abs(a[2]))
pd.DataFrame(pairs,columns=['field_a','field_b','pearson_r']).to_csv(OUT/'16_sorted_correlations.csv',index=False)
steps=[]
for case in r['scenarios']:
    f=case['feature_values']
    assert all(num[k].min()<=x<=num[k].max() for k,x in f.items())
    for model,target in [('numeric_ols','fitted_popularity'),('binary_lpm','fitted_popular20_linear_probability')]:
        total=0
        for field,coef in r[model]['coefficients'].items():
            val=1 if field=='const' else f[field]
            total+=val*coef
            steps.append(dict(case=case['case'],model=model,field=field,value=val,coefficient=coef,product=coef*val,running_sum=total))
        assert abs(total-case[target])<1e-10
put('17_scenario_arithmetic',steps)
put('18_scenarios',[dict(case=c['case'],**c['feature_values'],score=c['fitted_popularity'],lpm=c['fitted_popular20_linear_probability'],outside_observed_margins=False) for c in r['scenarios']])
put('19_binary_frequencies',[dict(variable=k,value=i,n=int((num[k]==i).sum()),share=float((num[k]==i).mean())) for k in num if num[k].nunique()==2 for i in [0,1]])
rows=[]
for k in num:
    counts,edges=np.histogram(num[k],bins=2 if num[k].nunique()==2 else 20)
    for i,count in enumerate(counts):rows.append(dict(variable=k,low=edges[i],high=edges[i+1],n=count))
put('20_distributions',rows)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,axes=plt.subplots(4,3,figsize=(12,12),layout='constrained')
for ax,k,label in zip(axes.flat,v['correlation_fields'],v['labels']):
    ax.hist(num[k],bins=[-.25,.25,.75,1.25] if num[k].nunique()==2 else 20,color='#16708a')
    ax.set_title(label);ax.set_ylabel('Songs');ax.ticklabel_format(axis='y',style='plain')
fig.suptitle('MusicOSet v2   /   592,784 songs   /   2010–2018',fontsize=16)
fig.savefig(ROOT/'outputs/figures/variable_distributions.png',dpi=130)
