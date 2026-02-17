def main():
   a = int(input("Enter your first number:-"))
   b = int(input("Enter your second number:-"))
   operator_input = input("Enter any operator:-")

   match operator_input:
       case n if operator_input == "+" :
           print(a+b)
       case n if operator_input == "-":
           print(a-b)
       case n if operator_input == "*":
           print(a*b)
       case n if operator_input == "/":
           print(a/b)             
if __name__ == "__main__":
    main()
print()    

def main():
   grade = int(input("Enter your grade pls:-"))

   match grade: 
    case n if  90 <= grade <= 100:
        print("You have got grade A")
    case n if 70 <= grade<= 89:
        print("You have got grade B")
    case n if  60 <= grade <= 69:
        print("You have got grade C")
    case n if 40 <= grade <= 59:
        print("You have got grade D")
    case n if 0 <= grade <= 39:
        print("You have got grade F")
    case _:
        print("Invalid grade ")                     
if __name__ == "__main__":
    main()
    


print()    
    
    
    
    
def main():
 print("Program menu is following :-")
 print("choose whatever program you want to run ")
 print("1.Start")
 print("2.Stop")
 print("3.Exit")

 user_input = input("Pls select any number from 1, 2 or 3  to run the following program :- ")

 match user_input:
    case n if user_input == "1" :
        print("Program is starting , pla wait!")
    case n if user_input == "2"  : 
        print("Program is being stopped !")
    case n if user_input == "3" : 
        print("You have exited the program")
    case _:
        print("Invalid program!  , pls enter the selected type (1,2 or 3)")
if __name__ == "__main__":
    main()

print()    

def main():
   sa = int(input("Enter your integer value :- "))
   
   match sa :
    case n if sa > 0 :
        print("Positive")
    case n if sa < 0 :
        print("Negative")
    case n if sa == 0 :
        print("Zero")
    case _:
        print("pls enter a correct integer")
                
if __name__ == "__main__":
    main()
    
print()

def get_larger_number(x, y):
    # Code Starts

    a = int(input("Enter your num1 "))
    b = int(input ("Enter your num2 "))
    
    Larger = max( a ,b)

    match Larger :
        case n if Larger == a :
             print(f"maximum number here is, {Larger}")
        case n if Larger == b :
            print(f"maximum number herer is , {Larger}")
        case _:
            print("Invalid program")
    # Code Ends

# Predefined inputs
a = 10
b = 5

# Function call
get_larger_number(a, b)

print()


def main():
    day = "Monday"
    
    match (day) : 
        case n if day == "Monday" or "Friday":
            print("Workday")
        case _: 
            print("Other day")     

if __name__ == "__main__":
    main()