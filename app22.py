# Student Management System

class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
        self.subjects = {}

    def add_subject(self, subject, score):
        self.subjects[subject] = score

    def get_average(self):
        if len(self.subjects) == 0:
            return 0

        total = sum(self.subjects.values())
        return total / len(self.subjects)

    def show_info(self):
        print(f"\nIsm: {self.name}")
        print(f"Yosh: {self.age}")
        print(f"Sinf: {self.grade}")

        print("Fanlar:")

        for subject, score in self.subjects.items():
            print(f"{subject}: {score}")

        print("O'rtacha baho:", self.get_average())


class School:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def show_students(self):
        print(f"\n=== {self.name} O'quvchilari ===")

        for student in self.students:
            print(student.name)

    def best_student(self):
        best = max(self.students, key=lambda s: s.get_average())

        print("\nEng yaxshi o'quvchi:")
        print(best.name, "-", best.get_average())


# School
school = School("Najot Talim")

# Students
s1 = Student("Xursandbek", 16, 10)
s2 = Student("Javohir", 17, 11)

# Fanlar
s1.add_subject("Python", 95)
s1.add_subject("Matematika", 88)
s1.add_subject("English", 91)

s2.add_subject("Python", 78)
s2.add_subject("Matematika", 85)
s2.add_subject("English", 80)

# Schoolga qo'shish
school.add_student(s1)
school.add_student(s2)

# Info
s1.show_info()
s2.show_info()

# Hamma studentlar
school.show_students()

# Best student
school.best_student()

print("\nDastur tugadi!")