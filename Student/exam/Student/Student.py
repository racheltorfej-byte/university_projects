class Student:

    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 20:
            self.grades.append(grade)
        else:
            print("Invalid grade")

    def calculate_average(self):
        if len(self.grades) == 0:
            return None

        return sum(self.grades) / len(self.grades)

    def __str__(self):
        average = self.calculate_average()

        if average is None:
            return f"Name: {self.name}, ID: {self.student_id}, No grades available"

        return f"Name: {self.name}, ID: {self.student_id}, Average: {average:.2f}"

    def __eq__(self, student2):
        average1 = self.calculate_average()
        average2 = student2.calculate_average()

        if average1 is None or average2 is None:
            return False

        return average1 == average2
