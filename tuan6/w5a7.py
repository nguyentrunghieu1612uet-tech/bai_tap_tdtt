def calculator(a,b,op):
    if op=='+': ans= a+b
    if op=='-': ans= a-b
    if op=='/': ans= a/b
    if op=='*': ans=a*b
    return round(ans,2)