a=list(map(int, open(0).read().split()))
b=[i for i in a if i!=min(a)]
c=[i for i in b if i!=min(b)]
if c:
    print(min(c))
else:
    print("-")