a,b,c,d=map(int,input().split())
q=b//a
if a*q==b and b*q==c and c*q==d:
    print("Yes")
else:
    print("No")