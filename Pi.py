import random 
import numpy as np
import matplotlib.pyplot as plt

random.seed(42)
t = 100000  
inside_count = 0
estimates = []
trials = []
inside_x, inside_y = [], []
outside_x, outside_y = [], []

for i in range(1, t + 1):
    x, y = random.uniform(-1, 1), random.uniform(-1, 1)
    dist = x**2 + y**2
    
    if dist <= 1:
        inside_count += 1
        if i <= 5000: 
            inside_x.append(x)
            inside_y.append(y)
    else:
        if i <= 5000:
            outside_x.append(x)
            outside_y.append(y)
    estimates.append(4 * inside_count / i)
    trials.append(i)

plt.figure(figsize=(8, 8))
circle = plt.Circle((0, 0), 1, color='blue', fill=False, linewidth=2)
plt.gca().add_patch(circle)
plt.scatter(inside_x, inside_y, color='green', s=1, label='Inside')
plt.scatter(outside_x, outside_y, color='red', s=1, label='Outside')
plt.xlim(-1.1, 1.1)
plt.ylim(-1.1, 1.1)
plt.gca().set_aspect('equal', adjustable='box')
plt.title("Monte Carlo Simulation: Points inside Circle")
plt.legend()
#plt.show()

plt.figure(figsize=(10, 5))
plt.plot(trials, estimates, label='Estimated $\pi$')
plt.axhline(y=np.pi, color='r', linestyle='--', label='True Value ($\pi$)')
plt.xlabel('Number of Trials')
plt.ylabel('Estimated Value')
plt.title('Convergence of $\pi$ over Trials')
plt.legend()
plt.grid(True)
#plt.show()
print(estimates[-1])
