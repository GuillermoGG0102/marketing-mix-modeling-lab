"""Synthetic decision uncertainty and matched-pair experiment planning."""
import numpy as np
import pandas as pd
from scipy.stats import norm
from scipy.optimize import minimize
from pathlib import Path
import zipfile
root=Path(__file__).resolve().parent
rng=np.random.default_rng(2026)
d = pd.read_csv(root/'datasets/experiments.csv')
d['change']=d.post-d.pre
p=d.pivot(index='pair',columns='treated',values='change')
x=(p[1]-p[0]).to_numpy()/5000
boot=rng.choice(x,(10000,len(x)),replace=True).mean(axis=1)
print('Bootstrap iROAS:',np.quantile(boot,[.025,.5,.975]))
for effect in [.25,.5,1.]:
    n=np.ceil(((norm.ppf(.975)+norm.ppf(.8))*x.std(ddof=1)/effect)**2)
    print('MDE',effect,'pairs (normal approximation)',int(n))
a=np.array([.25,.5,.7]); h=np.array([18000,15000,22000]); b=np.array([45000,38000,55000]); current=np.array([18000.,15000.,22000.])
# Illustrative uncertainty, not fitted posterior. Mean-one lognormal multipliers.
s=.30; draws=b*rng.lognormal(-s*s/2,s,(10000,3))
def rev(x): return draws@(x/(h*(1-a)+x))
def gain(x): return rev(x)-rev(current)
cons={'type':'eq','fun':lambda x:x.sum()-current.sum()}
bounds=list(zip(current*.5,current*1.5))
for risk in [0,1,2]:
    def obj(w):
        g=gain(w*1000); return -(g.mean()-risk*g.std())/1000
    r=minimize(obj,current/1000,method='SLSQP',bounds=[(l/1000,u/1000) for l,u in bounds],constraints={'type':'eq','fun':lambda w:w.sum()-55},options={'ftol':1e-10})
    assert r.success,r.message
    v=r.x*1000; g=gain(v)
    print('Risk',risk,'allocation',np.round(v,2),'mean gain',round(g.mean(),2),'SD',round(g.std(),2),'P(loss)',round((g<-.01).mean(),4))
