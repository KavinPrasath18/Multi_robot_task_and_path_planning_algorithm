# import matplotlib.pyplot as plt
# from shapely.geometry import Polygon

# obstacle = Polygon([
#     (4, 3),
#     (7, 3),
#     (7, 6),
#     (4, 6)
# ])

# robot_radius = 0.5

# inflated_obstacle = obstacle.buffer(robot_radius)



# def plot_polygon(poly, color, label):

#     x, y = poly.exterior.xy

#     plt.fill(x, y, alpha=0.4,
#              color=color, label=label)

# plot_polygon(obstacle, "blue", "Original obstacle")

# plot_polygon(inflated_obstacle, "red", "Inflated obstacle")

# plt.axis("equal")
# plt.legend()
# plt.grid()
# plt.show()


import matplotlib.pyplot as plt
from shapely.geometry import Polygon, Point, LineString

start = Point(1, 5)
goal = Point(11, 5)

obstacles = [

    Polygon([
        (3, 3),
        (5, 3),
        (5, 7),
        (3, 7)
    ]),

    Polygon([
        (6, 1),
        (8, 1),
        (8, 4),
        (6, 4)
    ]),

    Polygon([
        (8, 6),
        (10, 6),
        (10, 9),
        (8, 9)
    ])

]

robot_radius = 0.3

inflated_obstacles = [
    obstacle.buffer(robot_radius)
    for obstacle in obstacles
]