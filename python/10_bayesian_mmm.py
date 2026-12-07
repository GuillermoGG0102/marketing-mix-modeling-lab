"""Bayesian MMM with fixed transformations; requires pymc and arviz."""
import numpy as np
import pandas as pd
import pymc as pm
import arviz as az
d=pd.read_csv("datasets/mmm_weekly.csv").query("region=='Madrid'").sort_values("week")
def transform(x,a,h):
    s=0; out=[]
    for v in x:
        s=v+a*s;out.append(s/(h+s))
    return out
X=np.column_stack([transform(d[c+"_spend"],a,h) for c,a,h in [("search",.25,18000),("social",.5,15000),("tv",.7,22000)]])
C=d[["trend","season","promo","price"]].to_numpy()
C=(C-C[:156].mean(0))/C[:156].std(0)
y=d.revenue.to_numpy()/100000
with pm.Model() as model:
    intercept=pm.Normal("intercept",1,1)
    control=pm.Normal("control",0,.5,shape=4)
    media=pm.HalfNormal("media",.6,shape=3)
    sigma=pm.HalfNormal("sigma",.2)
    mu=intercept+C[:156]@control+X[:156]@media
    pm.Normal("y",mu,sigma,observed=y[:156])
    idata=pm.sample(1000,tune=1000,chains=4,cores=1,target_accept=.95,random_seed=42)
print(az.summary(idata,var_names=["media","sigma","control","intercept"]))
p=idata.posterior
pred=float(p.intercept.mean())+C[156:]@p.control.mean(("chain","draw")).values+X[156:]@p.media.mean(("chain","draw")).values
print("Test MAE EUR",np.mean(abs(pred-y[156:]))*100000)
