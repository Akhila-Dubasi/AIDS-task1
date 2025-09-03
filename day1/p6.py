sno=int(input("Enter student number"))
sname=input("Enter student name")
eng,math,phy=map(int(input("Enter the marks")))
total=eng+math+phy
avg=round((eng+math+phy)/3,2)
print("Student Number:",sno)
print("Student Name:",sname)
print("Total marks",total)
print("Average marks",avg)
