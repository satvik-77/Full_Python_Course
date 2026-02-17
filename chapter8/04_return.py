def avg_of_3():
    a = int(input("Enter a number:-"))
    b = int(input("Enter a number:-"))
    c = int(input("Enter a number:-"))
    
    average = (a+b+c)/3
    
    return average # we use return value so whenever we are requried to use that value we got from the function and we can use it.
    
    # like we used the average value and assing it somwhere we want to use it a gain.


result =  avg_of_3()
print("avg of the 3 numbers are:" , result)


spent = int(input("Enter how much you have spent:-"))
total_spent = result + spent 

print(total_spent)