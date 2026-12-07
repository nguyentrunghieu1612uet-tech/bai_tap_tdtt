def mn(a,b):
    return min(a,b)
a,b,c=map(int,input().split())
print(mn(mn(a,b),c))