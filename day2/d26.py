"""n=int(input(""))
for i in range(1,10+1):
    print(n,"*",i,"=",(n*i))
n=int(input("enter"))
s=0
while(n>0):
    s=s+n%10
    n=n//10
print(s
n=int(input("enter"))
t=n%10
while(n>0):
    x=n%10
    n=n//10
print("first digit",x)
print("last digit",t)
n=int(input("enter"))
t=n%10
while(n>0):
    x=n%10
    n=n//10
print("sum",x+t)
for i in range(0,256):
    print("character",chr(i),"->",i)
n=int(input("Enter"))
for i in range(n):
    for j in range(n):
        if(i==j or i+j==n-1):
            print("$",end=" ")
        else:
            print("*",end=" ")
    print()
def prime(n):
    c=0
    for i in range(2,n+1):
        f=0
        for j in range(2,i):
            if(i%j==0):
                f=1
                break
        if(f==0):
            c=c+1
    print(c)
print(prime(int(input("enter"))))
def palindrom(n):
    for i in range(n+1):
        t=i
        s=0
        r=0
        while(t>0):
            r=t%10
            s=s*10+r
            t=t//10
        if(i==s):
            print(i)
print(palindrom(int(input())))
def armstrong(n):
    for i in range(n+1):
        t=i
        s=0
        r=0
        while(t>0):
            r=t%10
            s=s+r*r*r
            t=t//10
        if(i==s):
            print(i)
print(armstrong(int(input())))
def fact(n):
    if(n==0 or n==1):
        return 1
    f=1
    while(n>1):
        f=f*n
        n=n-1
    return f
def strong(n):
    for i in range(n):
        t=i
        r=0
        s=0
        while(t>0):
            r=t%10
            s=s+fact(r)
            t=t//10
        if(i==s):
            print(i)
strong(146)
def perfect(n):
    for i in range(1,n+1):
        s=0
        for j in range(1,i):
            if(i%j==0):
                s=s+j
        if(s==i):
            print(i)
perfect(100)

def prime(n):
    c=0
    for i in range(2,n+1):
        f=0
        for j in range(2,i):
            if(i%j==0):
                f=1
                break
        if(f==0):
            c=c+1
    print(c)
print(prime(int(input("enter"))))"""
def prime(n):
    if(n==1):
        return False
    f=0
    for j in range(2,n):
        if(n%j==0):
            f=1
            break
    if(f==0):
         return True
    else:
         return False
def primefactors(n):
        for j in range(1,n):
            if(n%j==0):
                  if(prime(j)):
                    print(j)
print(primefactors(int(input("enter"))))

        


