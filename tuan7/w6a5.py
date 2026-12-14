ds=list(map(int,input().split()))
d={'positives':[],'negatives':[],'zeros':[]}
for i in ds:
    if i > 0:
        d['positives'].append(i)
    if i < 0:
        d['negatives'].append(i)
    if i==0:
        d['zeros'].append(i)
print(d)