n,x=map(int,input().split())
a=list(map(int,input().split()))
found=False
for i in range (len(a)):
    if a[i]==x:
        print('Yes')
        print(i, end=' ')
        found=True
        break
if not found:
    print('No')