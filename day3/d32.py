def secondlargest(x):
    smax=-1
    max=-1
    for i in x:
        if i>max:
            smax=max
            max=i
        elif i>smax and i!=max:
            smax=i
    return smax
x=secondlargest({6,34,678,23,784})
print(x)