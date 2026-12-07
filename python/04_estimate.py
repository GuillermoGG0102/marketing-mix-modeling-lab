"""Estimate unknown adstock and saturation with temporal validation."""
import itertools
import numpy as np
import pandas as pd
d=pd.read_csv("datasets/mmm_weekly.csv").query("region == 'Madrid'").sort_values("week")
y=d.revenue.to_numpy()
base=np.column_stack([np.ones(len(d)),d[["trend","season","promo","price"]]])
channels=["search","social","tv"]
def response(x,a,h):
    s=0; out=[]
    for v in x:
        s=v+a*s; out.append(s/(h+s))
    return np.array(out)
options=[]
for ch in channels:
    x=d[ch+"_spend"].to_numpy()
    med=np.median(x[:104])
    options.append([(a,h,response(x,a,h)) for a in [.1,.4,.7,.9] for h in [med*.5,med,med*2]])
best=None
for combo in itertools.product(*options):
    X=np.column_stack([base]+[c[2] for c in combo])
    b=np.linalg.lstsq(X[:104],y[:104],rcond=None)[0]
    if np.any(b[-3:]<0): continue
    mae=np.mean(np.abs(X[104:156]@b-y[104:156]))
    if best is None or mae<best[0]: best=(mae,combo,X)
if best is None: raise RuntimeError("No admissible candidate")
mae,combo,X=best
b=np.linalg.lstsq(X[:156],y[:156],rcond=None)[0]
print("Validation MAE",mae,"Parameters",[(c[0],c[1]) for c in combo])
print("Test MAE",np.mean(np.abs(X[156:]@b-y[156:])))
print("Refit channel coefficients",b[-3:])
if np.any(b[-3:]<0): print("WARNING: negative refit coefficient; attribution not admissible")
