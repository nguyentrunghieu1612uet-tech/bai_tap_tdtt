def find_k(ds,k):
    for i in range(len(ds)):
        if ds[i]==k:
            return i
    return -1