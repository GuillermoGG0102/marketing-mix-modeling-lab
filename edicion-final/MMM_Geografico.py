import numpy as np
import pandas as pd
from scipy.linalg import lstsq
from pathlib import Path
from zipfile import ZipFile
p=Path(__file__).resolve().parent
d = pd.read_csv(p/'datasets/mmm_weekly.csv')
truth = pd.read_csv(p/'datasets/ground_truth/contributions.csv')
d=d.merge(truth,on=['week','region'],validate='one_to_one').sort_values(['region','week'])
regions=sorted(d.region.unique()); scales={'Madrid':1,'Catalunya':.85,'Andalucia':.7,'Valencia':.55}
d['scale']=d.region.map(scales)
for ch,a,h in [('search',.25,18000),('social',.5,15000),('tv',.7,22000)]:
    def transform(s):
        stock=0; out=[]
        for v in s:
            stock=v+a*stock; out.append(stock)
        return pd.Series(out,index=s.index)
    stock=d.groupby('region')[ch+'_spend'].transform(transform)
    d[ch+'_x']=stock/(h*d.scale+stock)
cols=['trend','season','promo','price','search_x','social_x','tv_x']
train=d.trend<104; val=(d.trend>=104)&(d.trend<156); test=d.trend>=156
mu=d.loc[train,cols].mean(); sd=d.loc[train,cols].std()
X=np.column_stack([np.ones(len(d)),(d[cols]-mu)/sd]); y=(d.revenue/d.scale).to_numpy(); g=pd.Categorical(d.region,categories=regions).codes
k=X.shape[1]; Z=np.concatenate([X*(g==i)[:,None] for i in range(len(regions))],axis=1)
# Penalize differences from the mean regional coefficient, not the common mean.
P=np.kron(np.eye(len(regions))-np.ones((len(regions),len(regions)))/len(regions),np.eye(k))
def fit(mask,lam):
    if np.isinf(lam): return np.tile(lstsq(X[mask],y[mask])[0],len(regions))
    return lstsq(np.vstack([Z[mask],np.sqrt(lam)*P]),np.r_[y[mask],np.zeros(P.shape[0])])[0]
def mae(mask,b): return np.mean(np.abs((Z[mask]@b-y[mask])*d.scale.to_numpy()[mask]))
choices=[0,.1,1,10,100,1000,10000,np.inf]
for lam in choices: print('lambda',lam,'validation MAE',round(mae(val,fit(train,lam)),2))
best=min(choices[1:-1],key=lambda l:mae(val,fit(train,l)))
for name,lam in [('independent',0),('partial',best),('complete',np.inf)]:
    b=fit(train|val,lam); print(name,'lambda',lam,'test MAE',round(mae(test,b),2))
    coeff=b.reshape(len(regions),k)[:,-3:]/sd.iloc[-3:].to_numpy()
    effects=X[test,-3:]*0 # use original uncentered responses for attribution
    effects=d.loc[test,cols[-3:]].to_numpy()*coeff[g[test]]*d.loc[test,'scale'].to_numpy()[:,None]
    actual=d.loc[test,['search','social','tv']].to_numpy()
    print('  contribution MAE',round(np.abs(effects-actual).mean(),2),'normalized coefficients',np.round(coeff,0).tolist())
