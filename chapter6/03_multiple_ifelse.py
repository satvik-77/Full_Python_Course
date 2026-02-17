a =  int(input("Enter your age:-"))


if a%2 == 0:
    print("number you have entered is even.")
else :
    print("Number you have entered is odd")
    #this if statement end here now the next if statement will start 

if a>=18:
    print("you are eligible to vote")
    print("happy for you :)")
elif a<0:
    print("you are putting invalid negative age , pls enter correct age ")    
elif a==0:
    print("your age is not valid, grow up first")    
else :
    print("you are not eligible to vote")



print("End of the program.")