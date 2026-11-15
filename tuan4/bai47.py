n=int(input())
a=list(map(int,input().split()))
d1,d2=0,0
for i in a:
    if i>0:
        d1+=1
for i in a:
    if i<0:
        d2+=1
print(d1,d2)
for i in a:
    if i>0:
        print (i, end=' ')
print(' ')
for i in a:
    if i<0:
        print (i, end=' ')