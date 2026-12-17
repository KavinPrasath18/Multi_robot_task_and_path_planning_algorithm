def cross(a,b,c):
    
    # 2D Cross product between two vectors
    
    ab = (b[0] - a[0],b[1] - a[1])
    ac = (c[0] - a[0],c[1] - a[1]) 
    
    return (ab[0]*ac[1] - ab[1]*ac[0])

def on_segment(a, b, c):

    # to see if a point is on the line segement

    return (
        min(a[0], b[0]) <= c[0] <= max(a[0], b[0])
        and
        min(a[1], b[1]) <= c[1] <= max(a[1], b[1])
    )

def line_intersects(a,b,c,d):
    
    # To check if two line segements intersect each other 
    
    o1 = cross(a,b,c)
    o2 = cross(a,b,d)
    o3 = cross(c,d,a)
    o4 = cross(c,d,b)
    
    if o1*o2 < 0 and o3*o4 < 0:
        return True
    
    if o1 == 0 and on_segment(a,b,c):
        return True
    
    if o2 == 0 and on_segment(a, b, d):
        return True

    if o3 == 0 and on_segment(c, d, a):
        return True

    if o4 == 0 and on_segment(c, d, b):
        return True
    

def polygon_orientation(polygon):
    
    # To check if the polygon vertices lie in a clockwise or anti - clockwise orientation
    
    n = len(polygon) 
    area = 0
    for i in range(n):
        vertice_1 = polygon[i]x
        vertice_2 = polygon[(i+1)%n]
        
        area += vertice_1[0]*vertice_2[1] - vertice_2[0]*vertice_1[1]
    if area!=0:
        return 1 if area > 0 else 0
    else:
        return "invalid"


def vertice_identification(polygon):
    
    """ Vertex Identification - Convex or Reflex - finds if the between vertex is convex or reflex , checks for left or right condition based
    on the orientation """
    
    orientation = polygon_orientation(polygon)
    n = len(polygon)
    
    convex = []
    concave = []
    
    for i in range(n):
        
        v1 = polygon[(i-1)%n]
        v2 = polygon[i]
        v3 = polygon[(i+1)%n]
        
        v12 = (v2[0] - v1[0],v2[1] - v1[1])
        v23 = (v3[0] - v2[0],v3[1] - v2[1])
        
        v123 = v12[0]*v23[1] - v12[1]*v23[0]
        
        if v123 > 0 and orientation == 1 or v123 < 0 and orientation == 0:
            convex.append(v2)
        else:
            concave.append(v2)
    
    return convex


def vertex_visbility(convex_vertices,curr_pos,all_obstacles):  
    
    """
    all_obstacles - intersecting obstacle from the path to the goal - list[list]
    convex_vertices - the convex vertices of the optimal obstacles - list[list]
    curr_pos - current_positon of the robot - (int,int)
    
    Return : visble vertices as list 
    """
    
    opt_vert = []
    for con_ver in convex_vertices:
        for i in con_ver:
            intersect = False
            for obstacle in all_obstacles:
                n = len(obstacle)
                
                for j in range(n):
                    
                    vertice1 = obstacle[j]
                    vertice2 = obstacle[(j+1)%n]
                    
                    if line_intersects(vertice1,vertice2,curr_pos,i):
                        intersect = True
                        break
                    
            if intersect == False:
                opt_vert.append(i)
                        
                        
                        
    return opt_vert
                    
                    

            
            
        

                    
    
    