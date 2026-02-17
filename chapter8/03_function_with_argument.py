def greet(name):    # here name inside the function is defined as variable.
    print("Good Day," + name)


greet("satvik")   # you can give the varible value to defined function wihtout asking for any type of any input. 
greet("shashi")
greet("vineet")
greet("vishal")


# you can also add many input value to the defined value of the given function.



def goodday(name, greet):
    print("GoodDay," + name )
    print(greet)
    return "ok"


goodday("satvik" , "thankyou")
goodday("shashi" , "thanks")
print(goodday, "ravi") 

result = goodday("satvik", "thankyou")
print("after greeting", result)









