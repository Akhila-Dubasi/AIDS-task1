class Student:
    def __init__(self):
        self.name = input("Enter name: ")
        self.roll = input("Enter roll number: ")
        self.marks = input("Enter marks: ")
    def display(self):
        print("Name:", self.name, "Roll Number:", self.roll, "Marks:", self.marks)
s1 = Student()
s2 = Student()
s1.display()
s2.display()
