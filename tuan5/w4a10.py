n=int(input())
max_count=0
x=1
for i in range(1,n+1):
    dem=1
    x=i
    while x!=1:
        dem+=1
        if x%2==0:
            x//=2
        else:
            x=3*x+1
    if dem>max_count:
        max_count=dem
        best=i

print(best,max_count)
    
