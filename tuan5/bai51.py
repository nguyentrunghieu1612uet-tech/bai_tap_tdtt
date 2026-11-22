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
tong=0
dem=0
for i in a:
    if songuyento(i)==True:
        print(i,end=" ")
        tong+=i
        dem+=1
if dem==0:
    print("-")
else:
    print()
    print(tong)
