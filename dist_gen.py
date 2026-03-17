import numpy as np
from engine import run
import matplotlib.pyplot as plt
from animate import generate_html as do

# Lagrange Triangular Initial Conditions (G=1)
masses = np.array([1.0, 1.0, 1.0])
side = 2.0
v_mag = np.sqrt(1 * sum(masses) / (side * np.sqrt(3))) # Speed for circularity

r1 = np.array([0.0, side / np.sqrt(3), 0.0])
r2 = np.array([-side / 2, -side / (2 * np.sqrt(3)), 0.0])
r3 = np.array([side / 2, -side / (2 * np.sqrt(3)), 0.0])

v1 = np.array([-v_mag, 0.0, 0.0])
v2 = np.array([v_mag * 0.5, -v_mag * np.sqrt(3)/2, 0.0])
v3 = np.array([v_mag * 0.5, v_mag * np.sqrt(3)/2, 0.0])
v3 = np.array([0.0, 0.0, 0.0])

# Butterfly Initial Conditions (Approximate periodic solution)
masses = np.array([1.0, 1.0, 1.0])

# Initial positions
r1 = np.array([-1.0, 0.0, 0.0])
r2 = np.array([1.0, 0.0, 0.0])
r3 = np.array([0.0, 0.0, 0.0])

# Initial velocities (precise values required)
v1 = np.array([0.30689, 0.12551, 0.0])
v2 = np.array([0.30689, 0.12551, 0.0])
v3 = np.array([-0.61378, -0.25102, 0.0])




state=np.array([[r1,v1],[r2,v2],[r3,v3]])

masses = np.array([3.0, 4.0, 5.0])

r1 = np.array([1.0, 3.0, 0.0]) # Mass 3
r2 = np.array([-2.0, -1.0, 0.0]) # Mass 4
r3 = np.array([1.0, -1.0, 0.0]) # Mass 5

v_zero = np.array([0.0, 0.0, 0.0])

state = np.array([
    [r1, v_zero],
    [r2, v_zero],
    [r3, v_zero]
])
# d = run(state, masses, 70, 0.001)


import numpy as np

# Side of triangle s = 2, Distance from center R = 2/sqrt(3)
R = 1.1547
v_mag = 0.57735  # Tangential velocity for G=1, M=1
masses = np.array([1.0, 1.0, 1.0])

r1 = np.array([0, R, 0])
r2 = np.array([-1.0, -0.57735, 0])
r3 = np.array([1.0, -0.57735, 0])

v1 = np.array([-v_mag, 0, 0])
v2 = np.array([v_mag * np.cos(np.pi/3), -v_mag * np.sin(np.pi/3), 0])
v3 = np.array([v_mag * np.cos(np.pi/3), v_mag * np.sin(np.pi/3), 0])

state = np.array([[r1, v1], [r2, v2], [r3, v3]])
# d = run(state, masses, 20, 0.01)


d=run(state,masses,100,0.1)
plt.axis('equal')

print('hi')
do(d)
plt.scatter(d[:,0,0,0],d[:,0,0,1], s=0.01)
plt.scatter(d[:,1,0,0],d[:,1,0,1], s=0.01)
plt.scatter(d[:,2,0,0],d[:,2,0,1], s=0.01)
plt.show()

