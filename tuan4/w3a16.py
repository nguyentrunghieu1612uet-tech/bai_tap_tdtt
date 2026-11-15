def round_down(n):
    if n==int(n):
        print(int(n),end=' ')
    elif n<0:
        print(int(n)-1,end=' ')
    else:
        print(int(n),end=' ')
def round_up(n):
    if n==int(n):
        print(int(n),end=' ')
    elif n<0:
        print(int(n),end=' ')
    else:    
        print(int(n)+1,end=' ')
def lamtron(n):
    if n<0:
        if abs((int(n))-n)>=abs(int(n)-1-n):
            print(int(n)-1)
        else:
            print(int(n))
    else:
        if abs((int(n)+1)-n)>abs(int(n)-n):
            print(int(n))
        else:
            print(int(n)+1)
n=float(input())
round_up(n)
round_down(n)
lamtron(n)