import json

class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def to_dict(self):
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "marks": self.marks
        }

FILE_NAME = "students.json"

def load_students():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

def add_student():
    roll_no = input("Enter Roll Number: ")
    name = input("Enter Name: ")

    try:
        marks = float(input("Enter Marks: "))
    except ValueError:
        print("Invalid marks!")
        return

    student = Student(roll_no, name, marks)
    students = load_students()
    students.append(student.to_dict())
    save_students(students)

    print("Student added successfully!")

def view_students():
    students = load_students()

    if not students:
        print("No student records found.")
        return

    print("\nStudent Records")
    print("-" * 40)

    for s in students:
        print(f"Roll No: {s['roll_no']}")
        print(f"Name: {s['name']}")
        print(f"Marks: {s['marks']}")
        print("-" * 40)

def search_student():
    roll_no = input("Enter Roll Number to Search: ")
    students = load_students()

    for s in students:
        if s["roll_no"] == roll_no:
            print("\nStudent Found")
            print(s)
            return

    print("Student not found!")

def delete_student():
    roll_no = input("Enter Roll Number to Delete: ")
    students = load_students()

    updated_students = [s for s in students if s["roll_no"] != roll_no]

    if len(updated_students) == len(students):
        print("Student not found!")
    else:
        save_students(updated_students)
        print("Student deleted successfully!")

def main():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()