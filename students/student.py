class Student:
    def __init__(self, name, year, age, nationality, marks=None):
        self.name = name
        self.year = year
        self.age = age
        self.nationality = nationality
        self.marks = marks if marks is not None else []

    def add_mark(self, mark):
        self.marks.append(mark)

    def average_mark(self):
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)

    def highest_mark(self):
        return max(self.marks) if self.marks else None

    def lowest_mark(self):
        return min(self.marks) if self.marks else None

    def display(self):
        print(f"Name: {self.name}")
        print(f"Year: {self.year}")
        print(f"Age: {self.age}")
        print(f"Nationality: {self.nationality}")
        print(f"Marks: {self.marks if self.marks else 'No marks recorded'}")
        if self.marks:
            print(f"Average Mark: {self.average_mark():.2f}")
        else:
            print("Average Mark: N/A")

