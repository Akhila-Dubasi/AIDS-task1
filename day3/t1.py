l=[]
l.append(("akhila",66))
l.append(("srija",95))
l.append(("jagruthi",94))
l.append(("Yashashwini",94))
l.append(("sudeeksha",98))
max_student = max(l, key=lambda student: student[1])
print(max_student[0])
for x in l:
    if x[1]>75:
        print(x[0],"-",x[1])
        