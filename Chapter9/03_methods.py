class Student:
    # defining function inside class 
    def __init__(self, name, grade): # init intialization of the function
        self.name = name   #attribute  
        self.grade = grade 
    def student_details(self): # another method, which takes the vakue from the predefined fucntion 
        print(f'student name is {self.name} and studies in class {self.grade}')

student1 = Student('satvik', 89)   
print(student1.name, student1.grade)

student2 = Student('vanshika', 100)
print(student2.name , student2.grade)

student1.student_details()

print(student1.__dict__)



student1.percentage = 90
print(student1.student_details())





