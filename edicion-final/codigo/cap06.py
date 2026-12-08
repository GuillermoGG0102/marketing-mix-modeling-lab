import numpy as np
phi=.6; h=2; sigma=10; e=20
print(phi**h*e, sigma*np.sqrt(sum(phi**(2*j) for j in range(h))))
