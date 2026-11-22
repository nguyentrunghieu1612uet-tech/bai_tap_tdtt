def tong_uoc(n):
    tong=0
    for i in range(1,n):
        if n%i==0:
            tong+=i
    return tong
a,b=map(int,input().split())
print("true" if tong_uoc(a)==b and tong_uoc(b)==a else"false")