"""Add eighth residual figure and three representative cases to approved MusicOSet analysis."""
from pathlib import Path
import pandas as pd,json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1];O=R/"outputs"
results=json.loads((O/"tables"/"provisional_model_results.json").read_text())
d=pd.read_csv(O/"tables"/"plot_sample_1500.csv")
fig,ax=plt.subplots(figsize=(9,5.7))
ax.scatter(d.pred_popularity,d.popularity-d.pred_popularity,alpha=.25,s=14)
ax.axhline(0,color="black",ls="--")
ax.set(xlabel="Fitted Spotify popularity (in sample)",ylabel="Residual: observed minus fitted",title="Residual check · linear popularity model")
fig.tight_layout();fig.savefig(O/"figures"/"08_popularity_residuals.png",dpi=170);plt.close(fig)
rows=[]
scenarios=[
 ("Low audio-feature case",{"instrumentalness":.8,"loudness":-16,"energy":.3,"explicit_01":0,"collab_01":0}),
 ("Middle audio-feature case",{"instrumentalness":.1,"loudness":-8,"energy":.6,"explicit_01":0,"collab_01":0}),
 ("Explicit collaboration case",{"instrumentalness":0,"loudness":-5,"energy":.8,"explicit_01":1,"collab_01":1})]
for name,features in scenarios:
    def pred(outcome):
        coef=results[outcome]["coefficients"]
        return coef["const"]+sum(coef[k]*v for k,v in features.items())
    rows.append({"scenario":name,**features,"fitted_popularity":round(pred("popularity"),2),"fitted_hit_linear_score":round(pred("hit"),3)})
(O/"tables"/"representative_scenarios.json").write_text(json.dumps(rows,indent=2))
print(json.dumps(rows,indent=2))
