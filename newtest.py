from src import vecpy as vp
import random
random.seed(0)
N = 20
L_x = [2 * (random.random() - 0.5) for i
       in range(N)]
L_y = [2 * (random.random() - 0.5) for j in range(N)]
L_z = [2 * (random.random() - 0.5) for k in range(N)]

L = [vp.Vec3d(L_x[i], L_y[i], L_z[i]) for i in range(N)]

vp.display(L)