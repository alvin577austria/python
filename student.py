class Student:
    count = 0
    total_age = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Student.count += 1
        Student.total_age += age

    def get_name(self):
        return self.name

    def get_age(self):
        return self.age

    @classmethod
    def get_count(cls):
        return cls.count

    @classmethod
    def get_total_age(cls):
        return cls.total_age

student1 = Student("John", 20)
student2 = Student("Jane", 22)
print(Student.get_count())
print(student1.get_name())
print(student2.get_name())
print(Student.get_total_age())
