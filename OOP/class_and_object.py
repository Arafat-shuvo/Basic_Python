# Classes, objects, attributes, and methods
class Student:
    def __init__(self, name, department):
        self.name = name
        self.department = department

    def introduce(self):
        print(f"My name is {self.name}. I study {self.department}.")

student = Student("Arafat", "Computer Science")
student.introduce()
