maths = int(input("Enter the marks you obtained in Maths:-"))
science = int(input("Enter the marks you obtained in Science:-"))
english = int(input("Enter the marks you obtained in English:-"))

if  33<= maths <= 100 : 
    print("you have passed the maths exam")

else: 
    print("you have failed in maths")
if  33<= science <= 100 : 
    print("you have passed the science")

else:
    print("you have failed in science")

if  33<= english <= 100 : 
    print("you have passed the english exam")
else:
    print("you have failed in english")

percentage = (maths + science + english )/ 300 *100     

if percentage >=40 :
    print("Congrats you PASSED the whole Exam with percentage of" , percentage)
else:
    print("You have failed the exam with percentange of", percentage)    