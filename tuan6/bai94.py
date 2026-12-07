def ucln(a,b):
    a,b=abs(a),abs(b)
    while b!=0:
        a,b=b,a%b
    return a
def pstg(a,b):
    if b<0: a,b=-a,-b
    k=ucln(a,b)
    a1=a//k
    b1=b//k
    if a1%b1==0:
        print(int(a1)//int(b1))
    elif abs(a1)<b1:
        print(f"{int(a1)}/{int(b1)}")
    else:
        c=abs(a1)//b1
        d=abs(a1)%b1
        if a1<0: c=-c
        print(f"{int(c)},{int(d)}/{int(b1)}")
a,b=map(int,input().split())
c,d=map(int,input().split())
pstg(a*d+b*c,b*d)
pstg(a*d-b*c,b*d)
pstg(a*c,b*d)
pstg(a*d,b*c)