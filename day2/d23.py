def grade(n,e,m,p):
    if(e>40 and m>40 and p>40):
        if(n>80):
            return "distenstion"
        elif(n>70):
            return "A"
        elif(n>50):
            return "B"
        else:
            return "c"
    else:
        return "fail"

sno=int(input("Enter student number"))
sname=input("Enter student name")
eng,math,phy=map(int,input("Enter the marks").split())
total=eng+math+phy
avg=round((eng+math+phy)/3,2)
print("Student Number:",sno)
print("Student Name:",sname)
print("Total marks",total)
print("Average marks",avg)
print("Grade :",grade(avg,eng,math,phy))

