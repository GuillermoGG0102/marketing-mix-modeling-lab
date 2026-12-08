from scipy.optimize import minimize_scalar
f=lambda x:100*x/(20+x)+80*(30-x)/(40-x)
r=minimize_scalar(lambda x:-f(x),bounds=(0,30),method='bounded')
print(r.x,30-r.x,-r.fun)
