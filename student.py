from courses import Course


class Student:
    def __init__(self, student_id: str, name: str, email: str, course: Course):
        self.student_id = student_id
        self.name = name
        self.email = email
        self.course = course

    def __str__(self):
        return f"ID: {self.student_id}, Name: {self.name}, Email: {self.email}, Course: {self.course.full_name}"
