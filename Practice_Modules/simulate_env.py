import matplotlib.pyplot as plt
import numpy as np

robot = np.array([2,3]) # Object position
task = np.array([12,8]) # Task position

obstacles = [            # Obstacles Positions
    np.array([
        [4, 2],
        [7, 2],
        [7, 5],
        [4, 5]
    ]),

    np.array([
        [8, 7],
        [10, 7],
        [10, 10],
        [8, 10]
    ]),

    np.array([
        [5, 9],
        [7, 9],
        [7, 11],
        [5, 11]
    ])
]

def euclidean_distance(a,b):
    return np.linalg.norm(b-a)

print("Distance to task is :",euclidean_distance(robot,task))

plt.figure(figsize=(9, 7))

for obstacle in obstacles:
    polygon = np.vstack([obstacle, obstacle[0]])

    plt.fill(
        polygon[:, 0],
        polygon[:, 1],
        alpha=0.5
    )

plt.scatter(*robot, label="Robot")
plt.scatter(*task, marker="*", s=150, label="task")

plt.plot(
    [robot[0], task[0]],
    [robot[1], task[1]],
    linestyle="--",
    label="Direct path"
)

plt.xlim(0, 15)
plt.ylim(0, 13)

plt.xlabel("X")
plt.ylabel("Y")
plt.title("Our First Robot Navigation Environment")

plt.grid()
plt.legend()
plt.axis("equal")
plt.show()