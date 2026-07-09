class Mark:
    def __init__(self, student_id, course_id, score):
        self.student_id = student_id
        self.course_id = course_id
        self.score = score

    def __repr__(self):
        return f"Mark(student_id={self.student_id}, course_id={self.course_id}, score={self.score})"
