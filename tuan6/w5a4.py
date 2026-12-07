def perfect(n):
    if n<0: return False
    tong=0
    for i in range(1,n):
        tong+=i
    return tong==n