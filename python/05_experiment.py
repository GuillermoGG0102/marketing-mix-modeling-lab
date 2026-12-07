import pandas as pd
from scipy.stats import t
import numpy as np
d=pd.read_csv("datasets/experiments.csv")
d["change"]=d.post-d.pre
p=d.pivot(index="pair",columns="treated",values="change")
delta=p[1]-p[0]
n=len(delta); estimate=delta.mean(); se=delta.std(ddof=1)/np.sqrt(n)
ci=estimate+np.array([-1,1])*t.ppf(.975,n-1)*se
print("Incremental revenue per treated geo:",estimate,"95% CI:",ci)
print("iROAS:",estimate/5000,"95% CI:",ci/5000)
