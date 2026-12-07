def p(x,n):
    return x**n
k,x=map(int,input().split())
tong=0
for i in range(k):
    a,n=map(int,input().split())
    tong+=a*p(x,n)
print(tong)
