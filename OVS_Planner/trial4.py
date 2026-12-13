import shapely as sply

""" Obstacles -> optimal obstacles -> obstacle vertex -> visible vertices -> optimal (left or right or side vertex based on selection rule)4
vertex -> move and repeat the process """

"""
OVS Planner Algorithm:

Input:  Start position p_s, goal position p_g, and obstacle set O
Output: Global path P_path of the robot (or empty set if no path is found)

1. Set current position p = p_s and current target p_v = p_g.
2. Initialize the path P_path = {p_s}.
3. Find intersecting obstacles O_in = CheckIntersect(L(p, p_v), O) along the straight segment from p to p_v.
4. Loop until a return condition is met:
   4.1. Find a candidate vertex p_opt_v = SearchOptVertex(p, p_v, O_in).
   4.2. If p_opt_v does not exist, return empty set.
   4.3. If CheckIntersect(L(p, p_opt_v), O) is empty:
        - Add p_opt_v to the path: P_path = P_path U {p_opt_v}.
        - If p_opt_v == p_g, return P_path.
        - Otherwise, update p = p_opt_v and reset p_v = p_g.
   4.4. Else (the segment to p_opt_v intersects obstacles):
        - Set the intermediate target p_v = p_opt_v.
   4.5. Recompute O_in = CheckIntersect(L(p, p_v), O).
""" 



robot = (0, 0)      # Robot Position 
goal = (12, 20)     # Goal Position 

obstacles = [
    [(2, 1), (5, 1), (5, 4), (2, 4)],

    [(8, 2), (16, 4), (12, 10), (6, 6)],

    [(4, 8), (8, 10), (4, 14)],

    [(16, 8), (20, 10), (16, 14)],

    [(8, 14), (10, 14), (10, 12), (14, 16)],

    [(4, 18), (10, 18), (6, 22), (2, 22)],
]

def cross(a,b,c):
    
    ab = (b[0] - a[0],b[1] - a[1])
    ac = (c[0] - a[0],c[1] - a[1]) 
    
    return (ab[0]*ac[1] - ab[1]*ac[0])

def find_edges(obstacle):
    edge_set = []
    for j in range(len(obstacle)): # Iteration of obstacle vertices
                
                vertice1 = obstacle[j]
                vertice2 = obstacle[(j+1)%len(obstacle)]
                
                edge = (vertice2[0] - vertice1[0], vertice2[1] - vertice1[1])
                edge_set.append(edge)

    return edge_set

def line_intersects(robot,goal,obstacles):
    
    goal_path = (goal[0]-robot[0],goal[1]-robot[1])
    n = len(obstacles)
    
    intersecting_obstacles = []
    
    for obstacle in range(n): # Iteration of the obstacles
        
        for i in find_edges(obstacle): # Edges of each obstacle
            
            o1 = cross(goal_path[0],goal_path[1],i[0])
            o2 = cross(goal_path[0],goal_path[1],i[1])
            
            
            
            
        