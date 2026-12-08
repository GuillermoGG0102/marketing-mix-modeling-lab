import numpy as np
f = lambda x,z: 100*x/(20+x)+80*z/(10+z)
a = np.array([20.,10.]); d = np.array([-1.,1.])
g = np.array([1.25,2.]); H = np.diag([-.0625,-.2])
print(f(*(a+d))-f(*a), g@d, g@d+.5*d@H@d)
