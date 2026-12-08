import numpy as np
rng=np.random.default_rng(42); x=0.; chain=[]
for i in range(12000):
    b=x+rng.normal()
    if np.log(rng.uniform()) < min(0,-.5*(b*b-x*x)): x=b
    chain.append(x)
print(np.mean(chain[2000:]),np.std(chain[2000:]))
