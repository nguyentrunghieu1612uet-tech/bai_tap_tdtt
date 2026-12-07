def isomorphic(a,b):
    di={}
    ve={}
    for x,y in zip(a,b):
        if x in di and di[x]!=y:
            return False
        if y in ve and ve[y]!=x:
            return False
        di[x]=y
        ve[y]=x
    return True