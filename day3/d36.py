def unique(x):
    y=[]
    for i in range(len(x)):
        c=0
        for j in range(len(x)):
            if(x[i]==x[j]):
                c+=1
        if(c==1):
            y.append(x[i])
    print(y)
unique([54,6,6,5,4,4])