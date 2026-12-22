import pandas as pd
import os

class Student:
    def __init__(self,Roll_no,Name,Maths,Science,English):
        self.Roll_no = Roll_no
        self.Name = Name
        self.Maths = Maths
        self.Science = Science
        self.English = English

    def Total_Marks(self):
        return self.Maths+self.Science+self.English

    def Average_Marks(self):
        return self.Total_Marks()/3

File = "Students.csv"

def load_data():
    if os.path.exists(File):
        return pd.read_csv(File)

    return pd.DataFrame(columns = ["Roll_no","Name","Maths","Science","English","Total_Marks","Average_Marks"])

def add_student():
    Roll_no = input("Enter Roll number:")
    Name = input("Enter Name:")

    pf = load_data()

    if not pf.empty and Roll_no in pf["Roll_no"].astype(str).values:
        print("Student with this Roll number already exists.")
        return

    try:
        Maths = float(input("Enter Maths Marks:"))
        Science = float(input("Enter Science Marks:"))
        English = float(input("Enter English Marks:"))

        if any(mark < 0 or mark > 100 for mark in [Maths,Science,English]):
            print("Marks should be between 0 and 100.")
            return

    except ValueError:
        print("Enter valid Marks.")

    student = Student(Roll_no,Name,Maths,Science,English)

    data = {
        "Roll_no": student.Roll_no,
        "Name": student.Name,
        "Maths": student.Maths,
        "Science": student.Science,
        "English": student.English,
        "Total_Marks": student.Total_Marks(),
        "Average_Marks": student.Average_Marks()
    }

    pf = pd.concat([pf,pd.DataFrame([data])], ignore_index = True)
    pf.to_csv(File, index=False)

    print("Student added successfully.")

def view_student():
    df = load_data()

    if df.empty:
        print("No student data available.")
        return
    else:
        print("\nStudents Records..")
        print(df.to_string(index=False))

def search_student():
    Roll_no = input("Enter Roll no to search:")

    df = load_data()

    result = df[df["Roll No"].astype(str) == Roll_no]

    if result.empty:
        print("Student not found!")
    else:
        print("\nStudent Details:")
        print(result.to_string(index=False))


while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Analyze Marks")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_student()

    elif choice == "3":
        search_student()

    elif choice == "4":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Try again.")




    

    