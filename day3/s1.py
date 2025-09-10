def length(s):
    c=0
    for i in s:
        c+=1
    return c-1
def compare(s1,s2):
    if s1==s2:
        print("given strings are same")
    else:
        print("Given strings ate not same")
def concate(s1,s2):
    s1=s1+s2
    return s1
print(length("Hello"))
compare("Hello","hello")
print(concate("Hello ","Hi"))