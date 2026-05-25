# Student Manager Application

students = []

# Function to add student
def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    student = {
        "Name": name,
        "Roll": roll
    }

    students.append(student)
    print("\n✅ Student added successfully!\n")


# Function to view students
def view_students():
    if len(students) == 0:
        print("\n⚠ No student records found.\n")
        return

    print("\n========== STUDENT LIST ==========")

    for index, student in enumerate(students, start=1):
        print(f"{index}. Name : {student['Name']}")
        print(f"   Roll : {student['Roll']}")
        print("----------------------------------")

    print()


# Function to delete student
def delete_student():
    if len(students) == 0:
        print("\n⚠ No students to delete.\n")
        return

    view_students()

    try:
        num = int(input("Enter student number to delete: "))

        if 1 <= num <= len(students):
            removed = students.pop(num - 1)
            print(f"\n❌ Student '{removed['Name']}' deleted successfully!\n")
        else:
            print("\n⚠ Invalid student number.\n")

    except ValueError:
        print("\n⚠ Please enter a valid number.\n")


def main():
    # Main menu loop
    while True:
        print("========== STUDENT MANAGER ==========")
        print("1. Add Student")
        print("2. View Students")
        print("3. Delete Student")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            delete_student()

        elif choice == "4":
            print("\n👋 Exiting program... Goodbye!")
            break

        else:
            print("\n⚠ Invalid choice! Please try again.\n")


if __name__ == "__main__":
    main()