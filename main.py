from students.student import Student
from students.student_manager import StudentManager


def main():
    manager = StudentManager()

    while True:
        print("\nWelcome to the Student Management System")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Add marks")
        print("7. Calculate average marks")
        print("8. Find highest and lowest marks")
        print("9. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            name = input("Enter the student's name: ").strip()
            year = input("Enter the student's year: ").strip()
            age = input("Enter the student's age: ").strip()
            nationality = input("Enter the student's nationality: ").strip()
            marks_input = input("Enter marks separated by spaces (optional): ").strip()
            marks = [int(mark) for mark in marks_input.split()] if marks_input else []

            student = Student(name, year, age, nationality, marks)
            manager.add_student(student)

        elif choice == "2":
            manager.show_students()

        elif choice == "3":
            name = input("Enter the student's name: ").strip()
            manager.search_student(name)

        elif choice == "4":
            current_name = input("Enter the current student name: ").strip()
            new_name = input("Enter a new name (leave blank to keep current): ").strip()
            new_year = input("Enter a new year (leave blank to keep current): ").strip()
            new_age = input("Enter a new age (leave blank to keep current): ").strip()
            new_nationality = input("Enter a new nationality (leave blank to keep current): ").strip()
            marks_input = input("Enter new marks separated by spaces (leave blank to keep current): ").strip()
            new_marks = [int(mark) for mark in marks_input.split()] if marks_input else None

            manager.update_student(
                current_name,
                name=new_name or None,
                year=new_year or None,
                age=new_age or None,
                nationality=new_nationality or None,
                marks=new_marks,
            )

        elif choice == "5":
            name = input("Enter the student's name: ").strip()
            manager.delete_student(name)

        elif choice == "6":
            name = input("Enter the student's name: ").strip()
            marks_input = input("Enter marks separated by spaces: ").strip()
            marks = [int(mark) for mark in marks_input.split()] if marks_input else []
            manager.add_marks(name, marks)

        elif choice == "7":
            name = input("Enter the student's name: ").strip()
            average = manager.calculate_average_marks(name)
            if average is not None:
                print(f"Average marks: {average:.2f}")

        elif choice == "8":
            name = input("Enter the student's name: ").strip()
            result = manager.find_highest_and_lowest_marks(name)
            if result is not None:
                highest, lowest = result
                print(f"Highest mark: {highest}")
                print(f"Lowest mark: {lowest}")

        elif choice == "9":
            print("Goodbye!")
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
