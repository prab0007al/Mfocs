import numpy as np
import matplotlib.pyplot as plt

# Define the constraints as equations
def constraint1(x1):
    return (200 - 5*x1) / 2  # 5x1 + 2x2 = 200

def constraint2(x1):
    return (150 - 3*x1) / 5  # 3x1 + 5x2 = 150

def constraint3(x1):
    return (100 - 5*x1) / 4  # 5x1 + 4x2 = 100

def constraint4(x1):
    return (80 - 8*x1) / 4   # 8x1 + 4x2 = 80

# Create a range of x1 values
x1 = np.linspace(0, 40, 400)

# Plot the constraint lines
plt.figure(figsize=(10, 8))
plt.plot(x1, constraint1(x1), label=r'$5x_1 + 2x_2 \leq 200$', color='blue')
plt.plot(x1, constraint2(x1), label=r'$3x_1 + 5x_2 \leq 150$', color='green')
plt.plot(x1, constraint3(x1), label=r'$5x_1 + 4x_2 \geq 100$', color='red')
plt.plot(x1, constraint4(x1), label=r'$8x_1 + 4x_2 \geq 80$', color='orange')

# Shade the feasible region (manually calculated corner points)
feasible_region = np.array([[0, 25], [10, 0], [36.84, 7.9], [0, 25]])
plt.fill(feasible_region[:,0], feasible_region[:,1], color='lightgray', alpha=0.5, label='Feasible Region')

# Plot the objective function (for illustration)
x1_obj = np.linspace(0, 40, 100)
x2_obj = (186.86 - 4*x1_obj) / 5  # f(x) = 4x1 + 5x2 = 186.86 (optimal value)
plt.plot(x1_obj, x2_obj, '--', color='black', label=r'$4x_1 + 5x_2 = 186.86$ (Max)')

# Add labels and legend
plt.xlabel(r'$x_1$', fontsize=12)
plt.ylabel(r'$x_2$', fontsize=12)
plt.xlim(0, 40)
plt.ylim(0, 50)
plt.title('Graphical Solution of LPP', fontsize=14)
plt.legend()
plt.grid(True)
plt.show()