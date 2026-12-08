"""Conjugate Bayesian regression, fixed transformations; independent posterior draws."""
import numpy as np
import pandas as pd
from scipy.stats import invgamma
from pathlib import Path
root=Path(__file__).resolve().parent
D=pd.read_csv(root/'datasets/mmm_weekly.csv').query("region=='Madrid'").sort_values('week')
Y=D.revenue.to_numpy(); cols=[]
for c,a,h in [('search',.25,18000),('social',.5,15000),('tv',.7,22000)]:
 s=0; z=[]
 for x in D[c+'_spend']: s=x+a*s; z.append(s/(h+s))
 cols.append(z)
X=np.column_stack([D[['trend','season','promo','price']],*cols]); n=156
mu=X[:n].mean(0); sd=X[:n].std(0); X=np.column_stack([np.ones(len(X)),(X-mu)/sd]); ym=Y[:n].mean(); ys=Y[:n].std(); y=(Y[:n]-ym)/ys
V0=np.eye(8)*10; P=np.linalg.inv(V0)+X[:n].T@X[:n]; V=np.linalg.inv(P); m=V@X[:n].T@y; a=2+n/2; b=1+.5*(y@y-m@P@m)
rng=np.random.default_rng(42); var=invgamma.rvs(a,scale=b,size=10000,random_state=rng); beta=m+rng.normal(size=(10000,8))@np.linalg.cholesky(V).T*np.sqrt(var[:,None]); pred=(beta@X[n:].T+rng.normal(size=(10000,len(Y)-n))*np.sqrt(var[:,None]))*ys+ym
print('MAE',np.mean(abs(pred.mean(0)-Y[n:]))); lo,hi=np.quantile(pred,[.025,.975],axis=0); print('Predictive coverage',np.mean((Y[n:]>=lo)&(Y[n:]<=hi)))
for i,c in enumerate(['search','social','tv']): print(c,np.quantile(beta[:,5+i]*ys/sd[4+i],[.025,.5,.975]))
