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
from tools import cross,line_intersects,vertice_identification,vertex_visbility # noqa: F401, I001

def OVS_Planner(robot,goal,obstacles):

    current_pos = robot # P
    goal_pos = goal     # Pv

    robot_path = [current_pos]

    obstacle_in = [] # list[list - contains vertices of each obstacle]

    # Optimal Obstacles
    for obstacle in obstacles:
        n = len(obstacle)
        
        for vertice in range(n):  
            
            vertice1 = obstacle[vertice]
            vertice2 = obstacle[(vertice+1)%n]
                
            if obstacle not in obstacle_in and  line_intersects(robot,goal,vertice1,vertice2):
                obstacle_in.append(obstacle)
                
    

    convex_vertices = [] # list[list - contains optimal vertices (convex vertices) of the poplygon]
    
    
    for i in obstacle_in:
        convex_vertices.append(vertice_identification(i))
    
    # visible vertices :
    print(convex_vertices)
    optimal_vertices = vertex_visbility(convex_vertices,current_pos,obstacle_in)
    
    print(type(optimal_vertices))
    print(optimal_vertices)
    
    
    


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

OVS_Planner(robot,goal,obstacles)
