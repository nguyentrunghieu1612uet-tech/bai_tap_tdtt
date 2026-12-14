ds=eval(input())
d={}
for key in ds:
    if ds[key] > k:
        d[key]=ds[key]

print(d)