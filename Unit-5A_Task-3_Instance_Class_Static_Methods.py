class Student:
    school = "ABC School"

    def instance_method(self):
        print("Name: Lakshanhya")

    @classmethod
    def class_method(cls):
        print("School:", cls.school)

    @staticmethod
    def static_method():
        print("Welcome to Python")

s1 = Student()

s1.instance_method()
Student.class_method()
Student.static_method()