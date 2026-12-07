"""Steady-state budget allocation using known synthetic Madrid parameters."""
import numpy as np
from scipy.optimize import minimize
a=np.array([.25,.5,.7]); h=np.array([18000,15000,22000]); b=np.array([45000,38000,55000])
current=np.array([18000.,15000.,22000.]); budget=current.sum()
def revenue(x):
    stock=x/(1-a)
    return b*stock/(h+stock)
def marginal(x):
    return b*h*(1-a)/(h*(1-a)+x)**2
res=minimize(lambda x:-revenue(x).sum(),current,method="SLSQP",bounds=[(.5*v,1.5*v) for v in current],constraints=[{"type":"eq","fun":lambda x:x.sum()-budget}],options={"ftol":1e-8,"maxiter":1000})
if not res.success: raise RuntimeError(res.message)
assert abs(res.x.sum()-budget)<.01
print("Current",current,"Optimized",res.x)
print("Incremental revenue",revenue(current).sum(),revenue(res.x).sum())
print("Marginal ROAS",marginal(res.x))
