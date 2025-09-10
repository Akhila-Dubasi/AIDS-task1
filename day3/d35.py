def frequency(x):
    map={}
    for i in x:
        if i in map:
            map[i]+=1
        else:
            map[i]=1
    print(map)
frequency([4,5,3,3,5,4,6,7,6,5])