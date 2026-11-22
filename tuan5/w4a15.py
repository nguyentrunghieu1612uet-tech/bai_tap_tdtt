con,chan=map(int,input().split())
if chan %2!=0 or chan<2*con or chan>4*con:
    print("invalid")
else:
    for ga in range(con+1):
        if ga*2 + (con-ga)*4 == chan:
            print(ga,con-ga)
            break