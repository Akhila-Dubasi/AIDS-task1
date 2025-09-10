def operation(s):
    counted=[]
    max_char=""
    max_count=0
    for i in s:
        if i not in counted:
            c=0
            for j in s:
                if j==i:
                    c+=1
            if c>max_count:
                max_count=c
                max_char=i
            counted.append(i)
    print(max_char)
operation("aaabbca")     