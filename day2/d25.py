"""def display(n):
    i=1
    while(i<=n):
        print(i)
        i=i+1
display(54)
def displayy():
    c=97
    while(c<=122):
        print(chr(c))
        c=c+1
displayy()
def fact(n):
    f=1
    while(n>1):
        f=f*n
        n=n-1
    return f
print(fact(5))"""
def prime(n):
    if(n==1):
        return False
    i=2
    f=0
    while(i*i<n):
        if(n%i==0):
            f=1
        i=i+1
    if(f==0):
        return True
    else:
        return False
print(prime(6))