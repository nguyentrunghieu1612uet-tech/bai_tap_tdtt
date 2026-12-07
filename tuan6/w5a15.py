def is_right_triangle(a,b,c):
    return any([a**2+b**2==c**2,a**2+c**2==b**2,c**2+b**2==a**2])
