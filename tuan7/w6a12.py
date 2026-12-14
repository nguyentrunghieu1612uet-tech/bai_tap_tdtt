ds=list(map(int,input().split()))
max_count=0
for i in ds:
    if ds.count(i) > max_count:
        max_count = ds.count(i)
        ans=i
    if ds.count(i) == max_count and i < ans:
        ans=i

print(ans)