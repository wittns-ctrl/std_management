class MarkManager:
    def __init__(self):
        self.marks = []

    def add_mark(self, mark):
        self.marks.append(mark)

    def list_marks(self):
        return self.marks
