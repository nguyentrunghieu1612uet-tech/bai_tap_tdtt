n=abs(int(input()))
dem=0
if n!=0:
    while n!=0:
        dem+=1
        n//=10
else:
    dem=1
print(dem)