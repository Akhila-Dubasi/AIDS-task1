def fundtoy(d):
    m=d/30
    y=m/12
    return m,y
a,b=map(fundtoy(400))
def pivalue():
    return 3.14
def iseven(n):
    if(n%2==0):
        return True
    else:
        return False
print(iseven(33))
def ispositive(n):
    if(n>0):
        return True
    else:
        return False
print(ispositive(33))
def isdivisible(n):
    if(n%5==0 and n%11==0):
        return True
    else:
        return False
print(isdivisible(55))
def isleapyear(y):
    if((y%4==0 and y%100!=0) or y%400==0):
        return True    
    else:
        return False
print(isleapyear(2028))
def isalphabet(c):
    if((ascii(c)>=65 and ascii(c)<=90) or (ascii(c)>=97 and ascii(c)<=122)):
        return True
    else:
        return False
print(isalphabet('s'))
def isvowel(c):
    if(c=='a' or c=='e' or c=='i' or c=='o' or c=='u' or c=='A' or c=='E' or c=='I' or c=='O' or c=='U'):
        return True
    else:
        return False
print(isvowel('a'))
def max(a,b,c):
    if(a>b):
        if(a>c):
            return a
        else:
            return c
    else:
        if(b>c):
            return b
        else:
            return c
print(max(8,3,5))
