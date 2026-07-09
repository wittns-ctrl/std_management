class TeacherManager:
    def __init__(self):
        self.teachers = []

    def add_teacher(self, teacher):
        self.teachers.append(teacher)

    def list_teachers(self):
        return self.teachers
