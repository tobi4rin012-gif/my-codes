class school:

    def __init__(self,name,roll_no,marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def average(self):
        return sum(self.marks)/len(self.marks)

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Average Mark:", self.average())

name = input("Enter student's name: ")
roll_no = input("Enter student's roll number: ")
marks = []
for i in range(3):
    marks.append(float(input("Enter mark:")))

student = school(name, roll_no, marks)
student.display()