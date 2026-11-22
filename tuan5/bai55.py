a=list(map(int,input().split()))
b=[i for i in a if i!=max(a)]
if b:
    print(max(b))
else:
    print("-")