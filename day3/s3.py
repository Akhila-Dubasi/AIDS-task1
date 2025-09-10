def count(s):
    c=0
    for x in s:
        if x=='a' or x=='e' or x=='i' or x=='o' or x=='u' or x=='A' or x=='E' or x=='I' or x=='O' or x=='U':
            c+=1
    print("Number of Vowels",c,"\nNumber of Consonents",len(s)-c)
count("Hello")