def songuyento(n):
    if n<2:
        return False
    i=2
    while i*i<=n:
        if n%i==0:
            return False
        i+=1
    return True
k=int(input())
dem=0
i=2
while dem<k:
    if songuyento(i)==True:
        print(i,end=" ")
        dem+=1
    i+=1
