n=int(input())
a=list(map(int,input().split()))
dem=0
for i in a:
    if i>0:
        dem+=1
print(dem)