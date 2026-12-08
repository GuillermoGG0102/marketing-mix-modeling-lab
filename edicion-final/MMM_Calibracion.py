"""Calibración experimental coherente con el estimando del MMM sintético."""
import numpy as np
import pandas as pd
from scipy.optimize import lsq_linear
from pathlib import Path
import sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('datasets')
d=pd.read_csv(root/'mmm_weekly.csv').query("region=='Madrid'").sort_values('week').reset_index(drop=True)
channels=['search','social','tv']; a=[.25,.5,.7]; h=[18000,15000,22000]
def transform(x,decay,half):
    s=0.; out=[]
    for v in x:
        s=v+decay*s; out.append(s/(half+s))
    return np.array(out)
X=np.column_stack([np.ones(len(d)),d[['trend','season','promo','price']],*[transform(d[c+'_spend'],aa,hh) for c,aa,hh in zip(channels,a,h)]])
y=d.revenue.to_numpy(); truth=pd.read_csv(root/'ground_truth/contributions.csv').query("region=='Madrid'").sort_values('week')[channels].to_numpy()
# Independent simulated experiments: one-week search pulse, 8-week outcome window.
rng=np.random.default_rng(2027); pulse=5000.; delta=[]
for start in range(10,130,4):
    x=d.search_spend.to_numpy().copy(); x[start]+=pulse
    diff=transform(x,a[0],h[0])-X[:,5]
    delta.append(diff[start:start+8].sum())
delta=np.array(delta); sigma=1200.; lift=45000*delta+rng.normal(0,sigma,len(delta))
# Reserve final 10 experiments as independent validation.
lo=np.r_[np.full(5,-np.inf),np.zeros(3)]; hi=np.full(8,np.inf)
for weight in [0,1,10]:
    A=X[:156]/3500; b=y[:156]/3500
    E=np.zeros((20,8)); E[:,5]=delta[:20]
    A=np.vstack([A,np.sqrt(weight)*E/sigma]); b=np.r_[b,np.sqrt(weight)*lift[:20]/sigma]
    coef=lsq_linear(A,b,bounds=(lo,hi)).x
    print(f'weight={weight} search_coef={coef[5]:.2f} test_MAE={np.mean(abs(X[156:]@coef-y[156:])):.2f} attribution_MAE={np.mean(abs(X[156:,5:]*coef[5:]-truth[156:])):.2f} experiment_holdout_MAE={np.mean(abs(delta[20:]*coef[5]-lift[20:])):.2f}')
print('True search coefficient: 45000; experiments: 20 calibration + 10 holdout')
