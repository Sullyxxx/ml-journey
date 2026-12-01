import numpy as np
def normalize(v):
    new=np.array([])
    for i in v:
        new=np.append(new,i/np.linalg.norm(v))
    return new
a=np.array([1,1])
print(normalize(a))