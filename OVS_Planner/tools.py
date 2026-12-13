def cross(a,b,c):
    
    ab = (b[0] - a[0],b[1] - a[1])
    ac = (c[0] - a[0],c[1] - a[1]) 
    
    return (ab[0]*ac[1] - ab[1]*ac[0])

def on_segment(a, b, c):

    return (
        min(a[0], b[0]) <= c[0] <= max(a[0], b[0])
        and
        min(a[1], b[1]) <= c[1] <= max(a[1], b[1])
    )

def line_intersects(a,b,c,d):
    
    o1 = cross(a,b,c)
    o2 = cross(a,b,d)
    o3 = cross(c,d,a)
    o4 = cross(c,d,b)
    
    if o1*o2 < 1 and o3*o4 < 1:
        return True
    
    if o1 == 0 and on_segment(a,b,c):
        return True
    
    if o2 == 0 and on_segment(a, b, d):
        return True

    if o3 == 0 and on_segment(c, d, a):
        return True

    if o4 == 0 and on_segment(c, d, b):
        return True
    
    
