ds=list(map(int,input().split()))
k=int(input())%len(ds)
print(ds[k:]+ds[:k])