def is_prime(n):
    if n<2:
        return False
    i=2
    while i*i<=n:
        if n%i==0:
            return False
        i+=1
    return True
while True:
    try:
        a,b=map(int,input().split())
    except (EOFError, ValueError):
        break
    tong=0
    for i in range(a,b+1):
        if is_prime(i):
            tong+=i
    print(tong)
