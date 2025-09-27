import math
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

# Function to find the orientation of the triplet (p, q, r)
def orientation(p, q, r):
    val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
    if val == 0:
        return 0  # collinear
    elif val > 0:
        return 1  # clockwise
    else:
        return 2  # counterclockwise

# Function to compute the square of the distance between two points
def dist_sq(p1, p2):
    return (p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2

# Function to find the convex hull using Graham's scan
def graham_scan(points):
    n = len(points)
    if n < 3:
        return []

    min_point = min(points, key=lambda p: (p[1], p[0]))
    sorted_points = sorted(points, key=lambda p: (math.atan2(p[1] - min_point[1], p[0] - min_point[0]), dist_sq(min_point, p)))

    hull = sorted_points[:2]

    hull_snapshots = [hull[:]]  # To store the hull progress for animation
    
    for p in sorted_points[2:]:
        while len(hull) > 1 and orientation(hull[-2], hull[-1], p) != 2:
            hull.pop()  # Remove points that form a non-counterclockwise turn
        hull.append(p)
        hull_snapshots.append(hull[:])  # Store snapshot of hull for animation
    
    return hull_snapshots

# Animation function
def animate_graham_scan(points):
    # Perform the Graham scan and collect snapshots of the hull building process
    hull_snapshots = graham_scan(points)

    # Setup figure and axis
    fig, ax = plt.subplots()
    ax.set_xlim(min(x) - 1, max(x) + 1)
    ax.set_ylim(min(y) - 1, max(y) + 1)
    ax.set_title("Graham Scan Convex Hull")

    # Scatter plot for points
    scatter = ax.scatter(*zip(*points), s=5)

    # Line plot for the convex hull
    hull_line, = ax.plot([], [], 'r-', lw=1)

    # Function to update the animation
    # Function to update the animation
    def update(frame):
        hull = hull_snapshots[frame]
        if frame == len(hull_snapshots) - 1:
            hull.append(hull[0])  # Only close the loop in the last frame
        hull_line.set_data(*zip(*hull))  # Update the hull line
        return hull_line,


    # Create animation
    ani = FuncAnimation(fig, update, frames=len(hull_snapshots), interval=500, repeat=False)

    plt.show()

# Example lists for x and y coordinates
x = np.random.randint(100, size=100)
y = np.random.randint(100, size=100)
# Converting the x and y coordinates into a list of points
points = []
for xi, yi in zip(x, y):
    points.append((xi, yi))

# Call the animation function
animate_graham_scan(points)
