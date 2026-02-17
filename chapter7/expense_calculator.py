income = float(input("enter your income pls: "))

print("Your income is" , income)
print()

while True:

    print("What do you want me do?")
    print()
    print("1.calculate your expenses")
    print("2.calcualte your savings ")
    print("3.click F to end the program")

    user_input = int(input("Enter the digit for the following work you wanna do:- "))
    
    if user_input == "F".lower():
        print("program ended")
        break

    elif user_input == 1 :
        print("lets do your expenses:- ")

        print("pls select your expenses with where you have spent :)") 

        food = int(input("Enter how much you expend on food:-"))
        cloth = int(input("Enter how  much you have expend on cloth:- "))
        transport = int(input("Enter how much you expend on transport :- "))
        other = int(input("Enter how much you have spent on other things:- "))
        
        print()

        total_spent = food + cloth + transport + other

        print("you have spent of total",total_spent)

        total_remains = total_spent - income
        if total_remains > 0 :

            print("total how much remains at you",total_remains)
        elif total_remains < 0 :
            print("you have spent more than your budget:(")  
        elif total_remains == 0 :
            print("you have spent all your income.")
        else :
            print("You have entered invalid numbers")   

        print("you have saved of total of", total_remains)     

    elif user_input == "2":
        print("let's calculate your savings")


        print(total_remains)   
    else :
        print("invalid program")    






        
        
        
        
    
    
