import json
from colorama import Fore, init

init(autoreset=True)


class StudentManager:
    def __init__(self):
        self.filename = "students.json"
        self.students = self.load_students()

    def load_students(self):
        try:
            with open(self.filename, "r") as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_students(self):
        with open(self.filename, "w") as file:
            json.dump(self.students, file, indent=4)

    def display_menu(self):
        print(Fore.CYAN + "\n" + "=" * 50)
        print(Fore.GREEN + "      STUDENT MANAGEMENT SYSTEM")
        print(Fore.CYAN + "=" * 50)
        print(Fore.YELLOW + "1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        print(Fore.CYAN + "=" * 50)

    def generate_student_id(self):
        if not self.students:
            return 1
        return max(student["id"] for student in self.students) + 1

    def add_student(self):
        name = input(Fore.YELLOW + "Enter student name: ").strip()
        age = input("Enter student age: ").strip()
        course = input("Enter student course: ").strip()

        if not name or not age or not course:
            print(Fore.RED + "All fields are required.\n")
            return

        try:
            age = int(age)
        except ValueError:
            print(Fore.RED + "Age must be a number.\n")
            return

        student = {
            "id": self.generate_student_id(),
            "name": name,
            "age": age,
            "course": course
        }

        self.students.append(student)
        self.save_students()

        print(Fore.GREEN + "Student added successfully!\n")

    def view_students(self):
        if not self.students:
            print(Fore.RED + "\nNo students found.\n")
            return

        print(Fore.MAGENTA + "\nStudent Records:")
        print(Fore.MAGENTA + "-" * 50)

        for student in self.students:
            print(Fore.WHITE +
                  f"ID: {student['id']} | "
                  f"Name: {student['name']} | "
                  f"Age: {student['age']} | "
                  f"Course: {student['course']}")

        print()

    def update_student(self):
        if not self.students:
            print(Fore.RED + "\nNo students to update.\n")
            return

        self.view_students()

        try:
            student_id = int(input(Fore.YELLOW + "Enter student ID to update: "))
        except ValueError:
            print(Fore.RED + "Invalid ID.\n")
            return

        for student in self.students:
            if student["id"] == student_id:
                print("Leave blank to keep current value.")

                name = input("New name: ").strip()
                age = input("New age: ").strip()
                course = input("New course: ").strip()

                if name:
                    student["name"] = name
                if age:
                    try:
                        student["age"] = int(age)
                    except ValueError:
                        print(Fore.RED + "Invalid age. Keeping old value.")
                if course:
                    student["course"] = course

                self.save_students()
                print(Fore.GREEN + "Student updated successfully!\n")
                return

        print(Fore.RED + "Student ID not found.\n")

    def delete_student(self):
        if not self.students:
            print(Fore.RED + "\nNo students to delete.\n")
            return

        self.view_students()

        try:
            student_id = int(input(Fore.YELLOW + "Enter student ID to delete: "))
        except ValueError:
            print(Fore.RED + "Invalid ID.\n")
            return

        for student in self.students:
            if student["id"] == student_id:
                self.students.remove(student)
                self.save_students()
                print(Fore.GREEN + "Student deleted successfully!\n")
                return

        print(Fore.RED + "Student ID not found.\n")

    def run(self):
        while True:
            self.display_menu()
            choice = input(Fore.CYAN + "Choose an option (1-5): ").strip()

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.view_students()
            elif choice == "3":
                self.update_student()
            elif choice == "4":
                self.delete_student()
            elif choice == "5":
                print(Fore.GREEN + "\nExiting system. Goodbye!\n")
                break
            else:
                print(Fore.RED + "Invalid option.\n")


if __name__ == "__main__":
    manager = StudentManager()
    manager.run()