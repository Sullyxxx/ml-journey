import matplotlib.pyplot as plt
import numpy as np
def projection(a,b):
    return (a@b)/np.linalg.norm(b)
a = np.array([10, 1])
b = np.array([3, 2])
proj = np.dot(a, b) / np.dot(b, b) * b

fig, ax = plt.subplots(figsize=(7, 7))

ax.quiver(0, 0, *a, color="blue",
          angles="xy", scale_units="xy", scale=1, label="a")

ax.quiver(0, 0, *b, color="green",
          angles="xy", scale_units="xy", scale=1, label="b")

ax.quiver(0, 0, *proj, color="orange",
          angles="xy", scale_units="xy", scale=1, label="Projection")
print(projection(a,b))
ax.plot([a[0], proj[0]], [a[1], proj[1]], "k--")

ax.set_xlim(-1, 6)
ax.set_ylim(-1, 6)
ax.set_aspect("equal")
ax.grid(True)
ax.legend()

plt.show()


