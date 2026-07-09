import json
from pathlib import Path

from .student import Student


class StudentManager:
    def __init__(self, storage_file="data/students.json"):
        self.storage_file = Path(storage_file)
        self.students = {}
        self.load_students()

    def add_student(self, student):
        key = student.name.lower()
        if key in self.students:
            print("Student already exists")
            return False

        self.students[key] = student
        self.save_students()
        print("Student added successfully")
        return True

    def get_all_students(self):
        return list(self.students.values())

    def show_students(self):
        if not self.students:
            print("No students found")
            return

        for student in self.get_all_students():
            student.display()
            print("-" * 20)

    def search_student(self, name):
        student = self.students.get(name.lower())
        if student is None:
            print("Student not found")
            return None

        student.display()
        return student

    def update_student(self, current_name, **kwargs):
        student = self.students.get(current_name.lower())
        if student is None:
            print("Student not found")
            return False

        for attr, value in kwargs.items():
            if value in (None, ""):
                continue
            if attr == "marks":
                student.marks = value
            else:
                setattr(student, attr, value)

        if "name" in kwargs and kwargs["name"] not in (None, ""):
            new_key = kwargs["name"].lower()
            self.students.pop(current_name.lower(), None)
            self.students[new_key] = student
            student.name = kwargs["name"]

        self.save_students()
        print("Student updated successfully")
        return True

    def delete_student(self, name):
        key = name.lower()
        if key not in self.students:
            print("Student not found")
            return False

        del self.students[key]
        self.save_students()
        print("Student deleted successfully")
        return True

    def add_marks(self, name, marks):
        student = self.students.get(name.lower())
        if student is None:
            print("Student not found")
            return False

        for mark in marks:
            student.add_mark(mark)

        self.save_students()
        print("Marks added successfully")
        return True

    def calculate_average_marks(self, name):
        student = self.search_student(name)
        if student is None:
            return None
        return student.average_mark()

    def find_highest_and_lowest_marks(self, name):
        student = self.search_student(name)
        if student is None:
            return None
        return student.highest_mark(), student.lowest_mark()

    def load_students(self):
        if not self.storage_file.exists():
            self.storage_file.parent.mkdir(parents=True, exist_ok=True)
            return

        with self.storage_file.open("r", encoding="utf-8") as file:
            raw_students = json.load(file)

        for item in raw_students:
            student = Student(
                name=item["name"],
                year=item["year"],
                age=item["age"],
                nationality=item["nationality"],
                marks=item.get("marks", []),
            )
            self.students[student.name.lower()] = student

    def save_students(self):
        self.storage_file.parent.mkdir(parents=True, exist_ok=True)
        data = []
        for student in self.get_all_students():
            data.append(
                {
                    "name": student.name,
                    "year": student.year,
                    "age": student.age,
                    "nationality": student.nationality,
                    "marks": student.marks,
                }
            )

        with self.storage_file.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

