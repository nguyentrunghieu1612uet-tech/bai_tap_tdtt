n=int(input())
a=[int(input()) for i in range(n)]
b={}
for x in a:
    b[x]=b.get(x,0)+1
mx=max(b,key=b.get)
k=b[mx]
print(mx,k)