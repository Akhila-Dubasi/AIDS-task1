def alloccurrences(s,a):
    l=[]
    for i in range(len(s)):
        if s[i]==a:
            l.append(i)
    return l
s=input("Enter String")
x=input("Enter the character to search")
print("All occurances of",x," are",alloccurrences(s,x))