ds=list(map(int,input().split()))
d=[]
for i in ds:
    if i not in d:
        d.append(i)

print(d)