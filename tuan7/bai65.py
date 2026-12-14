def doixung(a):
    i=0
    while i*2<len(a):
        if a[i]!=a[len(a)-1-i]:
            return False
        i+=1
    return True
a=input()
if doixung(a)==True:
    print("Yes")
else:
    print("No")