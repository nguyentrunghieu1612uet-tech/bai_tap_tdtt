def ucln(a,b):
    i=1
    while i <= min(a,b):
        if a%i==0 and b%i==0:
            ucln=i
        i+=1
    return ucln
a,b=map(int,input().split())
k=ucln(a,b)
print(f"{int(a/k)}/{int(b/k)}")
