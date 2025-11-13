# mawiqlar2_1311

class Student:
    def __init__(self, name, student_id):
        self.name = name  
        self.student_id = student_id  
        self.__grades = [] 

   
    def add_grade(self, grade):
        self.__grades.append(grade)

   
    def get_average(self):
        if not self.__grades:
            return 0
        return sum(self.__grades) / len(self.__grades)

class Teacher:
    def __init__(self, name):
        self.name = name 

   
    def add_grade(self, student, grade):
        student.add_grade(grade) 


student1 = Student("Ali", 12345)


teacher = Teacher("Mr. Ahmed")


teacher.add_grade(student1, 90)
teacher.add_grade(student1, 80)
teacher.add_grade(student1, 70)


print(f"{student1.name} ning o'rtacha bahosi: {student1.get_average()}")

student2 = Student("Zuhra", 67890)


teacher.add_grade(student2, 85)
teacher.add_grade(student2, 95)


print(f"{student2.name} ning o'rtacha bahosi: {student2.get_average()}")
