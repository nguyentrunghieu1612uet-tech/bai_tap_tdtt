def check_difference(n):
    return len(str(n))==len(set(str(n)))
i=1
n=int(input())
dem=0
while i**2<=n:
    if check_difference(i**2):
        print(i**2,end=" ")
        dem+=1
    i+=1
if dem==0: print("No number")
