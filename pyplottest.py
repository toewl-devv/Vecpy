import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Vector components
x, y, z = 2, 3, 4

# Create figure
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Plot vector from origin
ax.quiver(0, 0, 0, x, y, z)
ax.quiver(2, 2, 2, 3, 3, 3)

# Set axis limits
ax.set_xlim([0, 5])
ax.set_ylim([0, 5])
ax.set_zlim([0, 5])

# Labels
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

plt.show()