import os

class Student:

    def __init__(self,file):
    	self.file=file

    def add_student(self,roll,name,dept,marks):
        with open(self.file, "a") as f:
            f.write(f"{roll},{name},{dept},{marks}\n")

        print("Student Added Successfully!")

    def view_students(self):
        try:
            with open(self.file, "r") as f:
                data = f.readlines()

                if not data:
                    print("No records found")
                    return

                for line in data:
                    roll, name, dept, marks = line.strip().split(",")
                    print(f"Roll:{roll} | Name:{name} | Dept:{dept} | Marks:{marks}")

        except FileNotFoundError:
            print("No student file found")

    def search_student(self,roll):
        with open(self.file, "r") as f:
            for line in f:
                record = line.strip().split(",")

                if record[0] == roll:
                    print("Student Found:")
                    print(line)
                    return

        print("Student not found")

    def update_student(self,roll,name,dept,marks):
        with open(self.file, "r") as f:
            data = f.readlines()

        with open("temp.txt", "w") as f:
            for line in data:
                record = line.strip().split(",")

                if record[0] == roll:
                    record[1] =name
                    record[2]=dept
                    record[3]=marks
                    line = ",".join(record) + "\n"

                f.write(line)

        os.remove(self.file)
        os.rename("temp.txt", self.file)

        print("Student Updated Successfully")

    def delete_student(self,roll):
        with open(self.file, "r") as f:
            data = f.readlines()

        with open("temp.txt", "w") as f:
            for line in data:
                record = line.strip().split(",")

                if record[0] != roll:
                    f.write(line)

        os.remove(self.file)
        os.rename("temp.txt", self.file)

        print("Student Deleted Successfully")


s = Student("students.txt")

while True:
    print("\n---- Student Management System ----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        roll = input("Enter Roll No: ")
        name = input("Enter Name: ")
        dept = input("Enter Department: ")
        marks = input("Enter Marks: ")
        s.add_student(roll,name,dept,marks)

    elif choice == "2":
        s.view_students()

    elif choice == "3":
        roll = input("Enter Roll No: ")
        s.search_student(roll)

    elif choice == "4":
        roll = input("Enter Roll No: ")
        name = input("Enter Name: ")
        dept = input("Enter Department: ")
        marks = input("Enter Marks: ")
        s.update_student(roll,name,dept,marks)

    elif choice == "5":
        roll = input("Enter Roll No: ")
        s.delete_student(roll)

    elif choice == "6":
        print("Program Exit..!")
        break

    else:
        print("Invalid choice")