import numpy as np
rng=np.random.default_rng(42); n=10000
w,z,u=rng.normal(size=(3,n)); x=.8*w+z+rng.normal(size=n)
y=2*x+3*z+u
cov=lambda a,b: np.cov(a,b,ddof=0)[0,1]
print(cov(x,y)/cov(x,x),cov(w,y)/cov(w,x))
