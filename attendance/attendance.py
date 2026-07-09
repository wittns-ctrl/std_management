class Attendance:
    def __init__(self, student_id, date, status):
        self.student_id = student_id
        self.date = date
        self.status = status

    def __repr__(self):
        return f"Attendance(student_id={self.student_id}, date={self.date}, status={self.status})"
