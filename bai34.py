def songuyento(n):
    if n<2:
        return False
    i=2
    while i*i<=n:
        if n%i==0:
            return False
        i+=1
    return True
m,n=map(int,input().split())
for i in range(m,n+1,1):
    if songuyento(i)==True:
        print(i,end=' ')

