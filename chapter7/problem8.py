n = int(input("Enter a number:-"))

for i in range(1 , n+1):
    print("" * 0, end="")
    print("*" * (2*i - 1) , end="")
    print("")

# two different methods but down is very closest one


n = int(input("Enter a number:-"))

for i in range(1, n+1):
    print("*" * i)
    