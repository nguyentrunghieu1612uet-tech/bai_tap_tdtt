ds=list(input().split())
d={}
for x in ds:
    key,value=x.split(":")
    if key in d:
        d[key].append(value)
    else:
        d[key]=[value]

print(d)