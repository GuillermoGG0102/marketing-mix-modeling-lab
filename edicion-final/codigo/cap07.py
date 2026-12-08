import numpy as np
m0,v0,z,v=2,1,3,.25
v1=1/(1/v0+1/v); m1=v1*(m0/v0+z/v)
print(m1,v1,m1+np.array([-1,1])*1.96*np.sqrt(v1),np.sqrt(v1+v))
