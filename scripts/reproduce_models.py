"""Reproduce BUAN 314 core models from publisher ZIPs without modifying source data.
Approved 5:1 hit/nonhit sampling, fixed seed 314. Run python scripts/reproduce_models.py
Requires Python 3.10+, numpy, pandas, statsmodels, matplotlib.
"""
from pathlib import Path
import os, zipfile, json
import numpy as np
import pandas as pd
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parents[1]
D = Path(os.environ.get("BUAN_DATA_DIR", ROOT / "data" / "raw"))
SOURCE = Path(os.environ.get("BUAN_EXPANDED_ZIP", D / "additional.zip"))
OUT = ROOT / "outputs" / "tables"
OUT.mkdir(parents=True, exist_ok=True)
if not SOURCE.exists():
    raise FileNotFoundError(f"Obtain expanded MusicOSet ZIP from publisher, then set BUAN_EXPANDED_ZIP: {SOURCE}")
with zipfile.ZipFile(SOURCE) as z:
    with z.open("hits_dataset.csv") as f:
        hits = pd.read_csv(f, sep="\t", low_memory=False)
    with z.open("nonhits_dataset.csv") as f:
        nonhits = pd.read_csv(f, sep="\t", low_memory=False)
hits["hit"] = 1
nonhits["hit"] = 0
rng = np.random.RandomState(314)
selected = nonhits.iloc[rng.choice(len(nonhits), size=5 * len(hits), replace=False)]
df = pd.concat([hits, selected], ignore_index=True)
features = ["instrumentalness", "loudness", "energy", "explicit_01", "collab_01"]
for c in ["popularity", "instrumentalness", "loudness", "energy"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")
df["explicit_01"] = df["explicit"].map({True:1, False:0, "True":1, "False":0})
df["collab_01"] = (df["song_type"] == "Collaboration").astype(int)
valid = df.dropna(subset=features + ["hit", "popularity"]).copy()
X = sm.add_constant(valid[features])
results = {"source_hit_rows": int(len(hits)), "source_nonhit_rows": int(len(nonhits)),
           "sample_rows_before_complete_cases": int(len(df)), "complete_case_rows": int(len(valid))}
for outcome in ["popularity", "hit"]:
    y = valid[outcome]
    model = sm.OLS(y, X).fit()
    fit = model.predict(X)
    row = {"r2": float(model.rsquared), "coefficients": model.params.to_dict()}
    if outcome == "popularity":
        row["rmse"] = float(np.sqrt(np.mean((fit - y) ** 2)))
    else:
        pred = (fit >= 0.5).astype(int)
        row.update({
            "accuracy": float((pred == y).mean()),
            "majority_accuracy": float(max(y.mean(), 1-y.mean())),
            "fraction_predictions_outside_0_1": float(((fit < 0) | (fit > 1)).mean()),
            "confusion": {
                "tn": int(((pred == 0) & (y == 0)).sum()),
                "fp": int(((pred == 1) & (y == 0)).sum()),
                "fn": int(((pred == 0) & (y == 1)).sum()),
                "tp": int(((pred == 1) & (y == 1)).sum())
            }
        })
    results[outcome] = row
    print(outcome, json.dumps(row, indent=2))
(OUT / "replicated_core_models.json").write_text(json.dumps(results, indent=2))
assert len(valid) == 71411, "Expected complete case count changed: investigate input or library changes"
assert abs(results["popularity"]["r2"] - 0.1683661145) < 1e-7
assert abs(results["hit"]["r2"] - 0.0623331875) < 1e-7
print("Reproduction checks passed; in-sample associations are not future forecasts.")
