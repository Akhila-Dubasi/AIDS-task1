def check(c):
    if((c>='a' and c<='z') or (c>='A' and c<='Z')):
        print("give is alphabet")
    elif(c>='0' and c<='9'):
        print("Given is number")
    else:
        print("Given is special character")
a=input("Enter")
check(a)