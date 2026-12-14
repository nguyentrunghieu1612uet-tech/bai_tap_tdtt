ds=list(map(int,input().split()))
print(tuple([i for i in ds if i%2==0]))
print(tuple([i for i in ds if i%2!=0]))
