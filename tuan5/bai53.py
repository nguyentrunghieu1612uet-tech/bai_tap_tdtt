def songuyento(n):
    if n<2:
        return False
    i=2
    while i*i<=n:
        if n%i==0:
            return False
        i+=1
    return True
a=list(map(int,input().split()))
snt=[i for i in a if songuyento(i)]
if snt:
    print(max(snt))
else:
    print("-")