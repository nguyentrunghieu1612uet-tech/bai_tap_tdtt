def reverse(n):
    if n==0: return 0
    rn=0
    while n!=0:
        rn=rn*10+n%10
        n//=10
    return rn
n=int(input())
dem=0
while n!=reverse(n):
    n+=reverse(n)
    dem+=1
print(dem,n)