a,b,c=map(int,input().split())
if max(a,b,c)>=a+b+c-max(a,b,c):
    print("Không phải tam giác")
elif a==b==c:
    print("Tam giác đều")
elif a==b or b==c or c==a:
    print("Tam giác cân")
else:
    print("Tam giác thường")