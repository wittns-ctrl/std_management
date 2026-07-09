import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from students.student import Student
from students.student_manager import StudentManager


def test_student_manager_supports_core_operations():
    manager = StudentManager()
    student = Student("Alice", "2nd", 18, "Kenyan")

    manager.add_student(student)
    assert manager.search_student("Alice") is student
    assert manager.get_all_students() == [student]

    manager.update_student("Alice", name="Alicia")
    assert manager.search_student("Alicia") is student
    assert student.name == "Alicia"

    manager.delete_student("Alicia")
    assert manager.get_all_students() == []


def test_student_manager_persists_students_to_disk(tmp_path):
    storage_file = tmp_path / "students.json"
    manager = StudentManager(storage_file=str(storage_file))
    manager.add_student(Student("Bob", "1st", 17, "Tanzanian"))

    reloaded_manager = StudentManager(storage_file=str(storage_file))
    reloaded_student = reloaded_manager.search_student("Bob")

    assert reloaded_student is not None
    assert reloaded_student.name == "Bob"


def test_student_manager_adds_marks_and_persists_them(tmp_path):
    storage_file = tmp_path / "students.json"
    manager = StudentManager(storage_file=str(storage_file))
    manager.add_student(Student("Cara", "3rd", 19, "Ugandan"))

    manager.add_marks("Cara", [70, 80, 90])

    reloaded_manager = StudentManager(storage_file=str(storage_file))
    reloaded_student = reloaded_manager.search_student("Cara")

    assert reloaded_student is not None
    assert reloaded_student.marks == [70, 80, 90]
    assert reloaded_student.average_mark() == 80.0
