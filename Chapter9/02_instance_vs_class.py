Name = input("enter your name pls : ")

lan = input("enter you language: ")
Salary = 0


if lan == "py":
    Salary += 1000000
else:
    Salary += 1000




class employee:
    name = Name      # this is class attribute 
    language = lan
    salary = Salary

        

# name = input()
employee1 = employee()  # this the setting up of the class
employee1.name = "Raghav"  # this is instance attrinbute, you can make it to have your data you want 
 
print(employee1.language, employee1.salary, employee1.name)



class car :
    color = "blue"
    brandname = "oppo"

car1 = car()  # this is neccesary to connect the object to the class 
print(car1.brandname)
print(car1.color)



