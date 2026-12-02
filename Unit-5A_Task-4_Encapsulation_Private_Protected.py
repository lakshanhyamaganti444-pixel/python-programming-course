class Student:
    def __init__(self):
        self._name = "Lakshanhya" 
        self.__age = 18             

    def display(self):
        print("Name:", self._name)
        print("Age:", self.__age)

s1 = Student()
s1.display()