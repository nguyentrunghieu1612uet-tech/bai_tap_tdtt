def ve(a,d):
    if a==1:
        print("*"*d)
    elif a==2:
        if d==1:print("*")
        else:
            print("*"+" "*(d-2)+"*")
d,r=map(int,input().split())
for i in range(1,r+1):
    if i==1 or i==r:
        ve(1,d)
    else:
        ve(2,d)
