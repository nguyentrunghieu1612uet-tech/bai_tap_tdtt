def gt(n):
    gt=1
    i=1
    while i<=n:
        gt*=i
        i+=1
    return gt
m=int(input())
tong=0
for i in range(m):
    n,k=map(int,input().split())
    tong+=int(gt(n)/(gt(k)*gt(n-k)))
print(tong)
