n=int(input())
a=list(map(int,input().split()))
dem=0
tong=0
for i in a:
    if i%5==0:
        print(i,end=' ')
        dem+=1
        tong+=i
if dem==0:
    print('-')
else:
    print()
    print (tong)