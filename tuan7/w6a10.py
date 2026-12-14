ds=list(map(int,input().split()))
k=int(input())
d=[]

for i in range(len(ds)-1):
    for j in range(i+1,len(ds)):
        if ds[i]+ds[j]==k and (ds[i],ds[j]) not in d:
            d.append((ds[i],ds[j]))

print(sorted(d))