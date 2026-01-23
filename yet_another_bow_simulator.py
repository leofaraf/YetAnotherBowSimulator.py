import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig = plt.figure(figsize=(11, 5))
ax_traj = fig.add_subplot(121, projection="3d")
ax_spd = fig.add_subplot(122)

ax_traj.set_title("Arrow 3D trajectory")

ax_spd.set_title("∫|v(t)|dt Riemann sum (P=10) or Length of Path")

plt.show()