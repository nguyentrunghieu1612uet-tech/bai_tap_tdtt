import math
t,m=map(int,input().split())
a=int(t//math.gcd(t,m))
b=int(m//math.gcd(t,m))
print(a,'/',b,sep="")