class Teacher:
    def __init__(self, teacher_id, name):
        self.teacher_id = teacher_id
        self.name = name

    def __repr__(self):
        return f"Teacher(teacher_id={self.teacher_id}, name={self.name})"
