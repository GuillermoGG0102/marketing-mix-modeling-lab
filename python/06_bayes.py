import pandas as pd
import numpy as np
d=pd.read_csv("datasets/experiments.csv")
d["change"]=d.post-d.pre
p=d.pivot(index="pair",columns="treated",values="change")
x=(p[1]-p[0])/5000
estimate=x.mean(); se=x.std(ddof=1)/np.sqrt(len(x))
for mu,sd in [(1.,1.),(3.,.5),(0.,5.)]:
    var=1/(1/sd**2+1/se**2)
    mean=var*(mu/sd**2+estimate/se**2)
    print("Prior",mu,sd,"Posterior",mean,np.sqrt(var),"95% interval",mean+np.array([-1,1])*1.96*np.sqrt(var))
