
def cross_product(a,b,c):
    return (c[1]-a[1])*(b[0]-a[0]) - (c[0]-a[0])*(b[1]-a[1]) # 2D cross product - x2*y1 - y2*x1

def intersect(a,b,c,d):
    
    o1 = cross_product(a,b,c)
    o2 = cross_product(a,b,d)
    
    o3 = cross_product(c,d,a)
    o4 = cross_product(c,d,b)
    
    if o3*o4 < 0 and o2*o1 < 0:
        return True
    

A = (1, 1)
B = (8, 8)

C = (1, 8)
D = (8, 1)

print(intersect(A, B, C, D))