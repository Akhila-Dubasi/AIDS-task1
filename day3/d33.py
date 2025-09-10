def count(x):
    for i in x:
        if(i%2==0):
            c=c+1
    return c
c=count({2,4,6,7,5989,547,886})
print(c)
