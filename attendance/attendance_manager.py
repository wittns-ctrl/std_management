class AttendanceManager:
    def __init__(self):
        self.attendance_records = []

    def add_attendance(self, attendance):
        self.attendance_records.append(attendance)

    def list_attendance(self):
        return self.attendance_records
