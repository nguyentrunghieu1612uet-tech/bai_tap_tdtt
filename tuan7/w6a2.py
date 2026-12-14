ds=list(map(int,input().split()))
d=[]
tong=0

for i in ds:
    tong+=i
    d.append(tong)

print(d)