def count(s):
    a=0
    d=0
    c=0
    for x in s:
        if(x.isalpha()):
            a+=1
        elif(x.isdigit()):
            d+=1
        else:
            c+=1
    print("\nNumber of Alphabtes",a,"\nNumber of digits",d,"\nnumber od special characters",c)
count("heLOO 1 75 @#")