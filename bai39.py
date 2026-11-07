def sochinhphuong(n):
    if n<0: return False
    k=int(n**0.5)
    test=n-k*k
    if test==0:
        return True
    else:
        return False
n=int(input())
if sochinhphuong(n)==True:
    print('Yes')
else:
    print('No')