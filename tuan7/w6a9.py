dict1=eval(input())
dict2=eval(input())

for key,value in dict2.items():
    if key in dict1:
        dict1[key] += value
    else:
        dict1[key] = dict2[key]

print(dict(sorted(dict1.items())))