# class always start with the capital letter 
class Employee:  #n class is blueprint or template 
    name = "satvik"
    language = "Python"
    salary = 100000000001


employee1 = Employee()     # employee1 is object, object can't be made without making of class
employee1.name = "Raghav"

print(employee1.language, employee1.salary, employee1.name)