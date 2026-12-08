from scipy.integrate import quad
import numpy as np
v, err = quad(lambda x: .5*x/(1+x),0,2)
print(v,1-np.log(3)/2,err)
