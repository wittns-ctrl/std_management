class Course:
    def __init__(self, course_id, title):
        self.course_id = course_id
        self.title = title

    def __repr__(self):
        return f"Course(course_id={self.course_id}, title={self.title})"
