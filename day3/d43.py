def remove(x,n):
    x=list(x)
    new=[]
    for i in range(len(x)):
        if(i!=n):
            new.append(x[i])
    print(new)
remove([875,6,4,3,7],2)