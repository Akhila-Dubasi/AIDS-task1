def operation(s):
    counted=[]
    min_char=""
    min_count=100
    for i in s:
        if i not in counted:
            c=0
            for j in s:
                if j==i:
                    c+=1
            if c<min_count:
                min_count=c
                min_char=i
            counted.append(i)
    print(min_char)
operation("aaabbca")     