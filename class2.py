class Person:
    total_people = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.total_people += 1

    def introduce(self):
        return f"My name is {self.name}, I am {self.age} years old."

    @classmethod
    def get_population(cls):
        return f"Total people: {cls.total_people}"

    @staticmethod
    def is_adult(age):
        return age >= 18


class Student(Person):
    total_students = 0

    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
        Student.total_students += 1

    def introduce(self):
        return f"I am {self.name}, a student with ID {self.student_id}."

    @classmethod
    def get_student_count(cls):
        return f"Total students: {cls.total_students}"


class Teacher(Person):
    total_teachers = 0

    def __init__(self, name, age, subject):
        super().__init__(name, age)   
        self.subject = subject
        Teacher.total_teachers += 1

    def introduce(self):
        return f"I am {self.name}, I teach {self.subject}."

    @classmethod
    def get_teacher_count(cls):
        return f"Total teachers: {cls.total_teachers}"



p1 = Person("Ali", 30)
s1 = Student("Saad", 20, "123")
t1 = Teacher("Dr. Khalid", 40, "Math")


print(p1.introduce())
print(s1.introduce())
print(t1.introduce())


print(Person.get_population())
print(Student.get_student_count())
print(Teacher.get_teacher_count())


print(Person.is_adult(17))
print(Person.is_adult(20))
