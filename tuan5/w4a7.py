def is_prime(n):
    if n<2:
        return False
    i=2
    while i*i<=n:
        if n%i==0:
            return False
        i+=1
    return True
n=int(input())
max_prime=2
for i in range (1,n+1):
    if n%i==0 and is_prime(i):
        max_prime=i
print(max_prime)
