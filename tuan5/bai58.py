n=int(input())
a=[int(input()) for i in range(n)]
b={}
for x in a:
    b[x]=b.get(x,0)+1
for so,tansuat in b.items():
    print(so,tansuat)