import numpy as np
import math
def lpnorm(v,p):
    if p==math.inf:
        return max(abs(i) for i in v)
    return sum(abs(i)**p for i in v)**(1/p)
x=np.array([3,-4])
print(lpnorm(x,1))
print(lpnorm(x,2))
print(lpnorm(x,np.inf))
