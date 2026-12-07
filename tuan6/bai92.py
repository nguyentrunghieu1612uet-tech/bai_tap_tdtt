def cong(a,b):
    return a+b
def chia(a,b):
    return a/b
a,b,c=map(int,input().split())
x=cong(a,cong(b,c))
y=round(cong(chia(a,b),c),2)
z=round(chia(a,cong(b,c)),3)
print(x,y,z)