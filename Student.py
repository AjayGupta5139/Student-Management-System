class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        return f"Name: {self.name}, Age: {self.age}"

class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self):
        name = input("Enter name: ")
        age = input("Enter age: ")
        student = Student(name, age)
        self.students.append(student)
        print("Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No students found.")
        else:
            for i, student in enumerate(self.students):
                print(f"{i+1}. {student.display()}")

    def search_student(self):
        name = input("Enter name to search: ")
        for student in self.students:
            if student.name.lower() == name.lower():
                print("Found:", student.display())
                return
        print("Student not found.")

    def delete_student(self):
        name = input("Enter name to delete: ")
        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                print("Student deleted.")
                return
        print("Student not found.")

manager = StudentManager()

while True:
    print("**Student management system**")
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        manager.add_student()
    elif choice == "2":
        manager.view_students()
    elif choice == "3":
        manager.search_student()
    elif choice == "4":
        manager.delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice!")