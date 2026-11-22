def sochinhphuong(n):
    if n<0:
        return False
    k=int(n**0.5)
    if n-k**2==0:
        return True
    else:
        return False
a=list(map(int,input().split()))
tong=0
dem=0
for i in a:
    if sochinhphuong(i)==True:
        tong+=i
        dem+=1
if dem==0:
    print("-")
else:    
    tbc=tong/dem
    print("{:.1f}".format(tbc))
