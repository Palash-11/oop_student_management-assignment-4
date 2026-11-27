class Student:
    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id
        self.__email = email  
        self.age = age
        self.department = department

    def get_email(self):
        return self.__email

    def set_email(self, new_email):
        if "@" in new_email and "." in new_email:
            self.__email = new_email
        else:
            print("Invalid email address.")

    def get_student_type(self):
        return "General Student"

    def calculate_result(self, *scores, bonus=0.0):
        if not scores:
            return round(bonus, 2)
        average = sum(scores) / len(scores)
        gpa = (average / 100) * 4.0 + bonus
        return round(min(gpa, 4.0), 2)

    def display_info(self):
        print(f"Type       : {self.get_student_type()}")
        print(f"Name       : {self.name}")
        print(f"Student ID : {self.student_id}")
        print(f"Email      : {self.__email}")
        print(f"Age        : {self.age}")
        print(f"Department : {self.department}")


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester, marks=None):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester
        self.__marks = list(marks) if marks is not None else []  

    def add_mark(self, mark):
        if 0 <= mark <= 100:
            self.__marks.append(mark)
        else:
            print("Mark must be between 0 and 100.")

    def get_marks(self):
        return list(self.__marks)

    def get_student_type(self):
        return "Undergraduate Student"

    def calculate_result(self, *extra_scores, bonus=0.0):
        all_scores = self.__marks + list(extra_scores)
        if not all_scores:
            return round(bonus, 2)
        average = sum(all_scores) / len(all_scores)
        gpa = (average / 100) * 4.0 + bonus
        return round(min(gpa, 4.0), 2)

    # Method Overriding
    def display_info(self):
        super().display_info()
        print(f"Semester   : {self.semester}")
        print(f"Marks      : {self.__marks}")
        print(f"GPA        : {self.calculate_result():.2f}")


class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic, cgpa=0.0):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic
        self.cgpa = cgpa

    def get_student_type(self):
        return "Graduate Student"

    def calculate_result(self, *extra_scores, bonus=0.0):
        if extra_scores:
            extra_gpa = (sum(extra_scores) / len(extra_scores) / 100) * 4.0
            combined = (self.cgpa + extra_gpa) / 2 + bonus
            return round(min(combined, 4.0), 2)
        return round(min(self.cgpa + bonus, 4.0), 2)

    def display_info(self):
        super().display_info()
        print(f"Research   : {self.research_topic}")
        print(f"CGPA       : {self.calculate_result():.2f}")


if __name__ == "__main__":
    ug = UndergraduateStudent(
        name="Tanvir Hasan",
        student_id="UG-2026-01",
        email="tanvir@yehoo.com",
        age=20,
        department="CSE",
        semester=4,
        marks=[85, 90, 78, 88],
    )

    grad = GraduateStudent(
        name="Nusrat Jahan",
        student_id="GR-2026-09",
        email="nusrat@gmail.com",
        age=24,
        department="AI & Data Science",
        research_topic="Bengali Leterature",
        cgpa=3.82,
    )

    students = [ug, grad]

    for person in students:
        print("=" * 40)
        person.display_info()
        print("With +0.10 bonus:", person.calculate_result(bonus=0.10))

    print("\n--- Overloaded calculate_result() calls ---")
    print("UG default result :", ug.calculate_result())
    print("UG + 1 extra quiz:", ug.calculate_result(95))
    print("UG + 2 scores + b:", ug.calculate_result(90, 92, bonus=0.05))
    print("Grad extra course:", grad.calculate_result(88, 94))

    ug.set_email("tanvir.yehoo.com")
    print("\nUpdated UG Email:", ug.get_email())