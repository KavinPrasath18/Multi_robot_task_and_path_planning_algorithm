import matplotlib.pyplot as plt


def cross(a,b,c): 
    # return : returns the cross product between two vectors to identify which side c lies on: i.e : left(+ve) or right(-ve) or collinear(zero)        
    return ((b[0] - a[0])*(c[1] - a[1]) - (c[0] - a[0])*(b[1]-a[1]))

def segment_intersect(a,b,c,d):
    # return : returns True if the wo line segments ab and cd interesect each other 
    o1 = cross(a,b,c)
    o2 = cross(a,b,d)
    
    o3 = cross(c,d,a)
    o4 = cross(c,d,b)
    
    if o1*o2 < 0  and o3*o4 < 0:
        return True
    
    
def segment_polygon_intersection(a,b,polygon):
    # return : returns True if the line segement intersects atleast one edge of the polyogn else returns false
    for j in polygon:
        n = len(j)
        for i in range(n):
            
            c = j[i]
            
            d = j[(i+1) % n]
            
            if segment_intersect (a,b,c,d):
                return True
        
    return False        


robot = [2,4] # robot postion

goal = [4,6] # target destination postion

obstacles = [

    [(5, 2), (8, 2), (8, 6), (5, 6)],

    [(9, 7), (11, 7), (11, 10), (9, 10)],

    [(2, 8), (4, 8), (4, 10), (2, 10)]

] # obstacle position

collision = segment_polygon_intersection(robot,goal,obstacles)

      

# Plotting of collisoin detection:

plt.figure(figsize=(9, 7))

for obstacle in obstacles:

    x = [p[0] for p in obstacle] + [obstacle[0][0]]
    y = [p[1] for p in obstacle] + [obstacle[0][1]]

    plt.fill(x, y, alpha=0.5)

plt.scatter(*robot, label="Robot")
plt.scatter(*goal, label="Goal")

plt.plot(
    [robot[0], goal[0]],
    [robot[1], goal[1]],
    linestyle="--",
    label="Direct Path"
)

plt.title(
    "Collision Detected!" if collision
    else "Path is Clear"
)

plt.xlabel("X")
plt.ylabel("Y")

plt.grid()
plt.legend()
plt.axis("equal")

plt.show()

print("Collision detected:", collision)