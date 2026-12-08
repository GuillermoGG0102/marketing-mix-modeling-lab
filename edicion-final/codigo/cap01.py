import numpy as np
X = np.array([[1,2],[2,4],[3,6],[1,0.]])
y = np.array([5,10,15,3.])
b, residual, rank, s = np.linalg.lstsq(X,y,rcond=None)
print(b, rank, s)
