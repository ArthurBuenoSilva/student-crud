from courses import Course
from student import Student


class StudentSystem:
    def __init__(self):
        self.students = []
        self.id_count = {}

    def _generate_id(self, course: Course) -> str:
        self.id_count[course.abbreviation] = self.id_count.get(course.abbreviation, 0) + 1
        return f"{course.abbreviation}-{self.id_count[course.abbreviation]}"

    def _get_student_by_id(self, student_id: str) -> Student | None:
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    @staticmethod
    def _get_course() -> Course:
        print("Available Courses:")
        for i, course in enumerate(Course, 1):
            print(f"{i}. {course.full_name} ({course.abbreviation})")

        while True:
            try:
                choice = int(input("Enter the number of the course: "))
                if 1 <= choice <= len(Course):
                    return list(Course)[choice - 1]
                else:
                    print("Invalid number. Please try again.")
            except (ValueError, IndexError):
                print("Invalid input. Please enter a number from the list above.")

    def create(self):
        name = input("Enter the student name: ")
        email = input("Enter the student email: ")
        course = self._get_course()
        student_id = self._generate_id(course)
        student = Student(student_id, name, email, course)
        self.students.append(student)
        print(f"Student {student.name} created successfully.")

    def list(self):
        for student in self.students:
            print(student)

    def update(self):
        student_id = input("Enter the ID of the student to update: ")
        student = self._get_student_by_id(student_id)

        if student:
            name = input("Enter the new name (leave blank to keep the current name): ")
            email = input("Enter the new email (leave blank to keep the current email): ")

            print(f"Current course: {student.course.full_name}.")
            change_course = input("Do you want to change the course? (y/n): ").lower()
            if change_course == "y":
                student.course = self._get_course()

            student.name = name or student.name
            student.email = email or student.email

            print(f"Student {student.name} updated successfully.")
        else:
            print("Student not found.")

    def delete(self):
        student_id = input("Enter the ID of the student to delete: ")
        student = self._get_student_by_id(student_id)

        if student:
            self.students.remove(student)
            print(f"Student {student.name} deleted successfully.")
        else:
            print("Student not found.")

    def run_menu(self):
        while True:
            print("\n--- Student Management System ---")
            print("1. Create a new student")
            print("2. List all students")
            print("3. Update a student's information")
            print("4. Delete a student")
            print("5. Exit")

            choice = input("\nSelect an option: ")

            if choice == '1':
                self.create()
            elif choice == '2':
                self.list()
            elif choice == '3':
                self.update()
            elif choice == '4':
                self.delete()
            elif choice == '5':
                print("Exiting the program.")
                break
            else:
                print("Invalid option. Please try again.")
