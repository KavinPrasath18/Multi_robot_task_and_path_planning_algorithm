def cross_product(a,b,c):
    
    ab = (b[0]-a[0],b[1]-a[1])
    
    bc = (c[0]-a[0],c[1]-a[1])
    
    return ab[0]*bc[1] - ab[1]*bc[0]

def polygon_orientation(polygon):
    
    n = len(polygon) 
    area = 0
    for i in range(n):
        vertice_1 = polygon[i]
        vertice_2 = polygon[(i+1)%n]
        
        area += vertice_1[0]*vertice_2[1] - vertice_2[0]*vertice_1[1]

    return 1 if area > 0 else 0

def vertice_identification(polygon):
    
    orientation = polygon_orientation(polygon)
    n = len(polygon)
    
    convex = []
    concave = []
    
    for i in range(n):
        
        v1 = polygon[i]
        v2 = polygon[(i+1)%n]
        v3 = polygon[(i+2)%n]
        
        v12 = (v2[0] - v1[0],v2[1] - v1[1])
        v23 = (v3[0] - v2[0],v3[1] - v2[1])
        
        v123 = v12[0]*v23[1] - v12[1]*v23[0]
        
        if v123 > 0 and orientation == 1 or v123 < 0 and orientation == 0:
            convex.append(v2)
        else:
            concave.append(v2)
    
    return convex,concave
polygon = [
    (0, 0),
    (4, 0),
    (4, 4),
    (2, 2),
    (0, 4)
]

convex, reflex = vertice_identification(polygon)

print("Convex vertices:", convex)
print("Reflex vertices:", reflex)