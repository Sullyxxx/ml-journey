import numpy as np
import math
def cosine(a,b):
    return (sum(a[i]*b[i] for i in range(len(a))))/(math.sqrt(sum(i**2 for i in a))*math.sqrt(sum(i**2 for i in b)) )
a = np.array([1, 0])
b = np.array([1, 1])
print(cosine(a, b))
print(math.sqrt(9))