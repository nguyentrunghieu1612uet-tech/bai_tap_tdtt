a=list(map(int,input().split()))
b=[i for i in a if i<0]
if b:
    print(max(b))
else:
    print("-")