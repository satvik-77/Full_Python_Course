#  Recursion is when a function calls itself in order to solve a problem.
# Think of it like breaking a big problem into smaller copies of the same problem, until you reach a simple base case.


# def factorial(n):
#     if n ==0 or n == 1:    #base case, this is where we tell recursion to stop.
#         return 1           # telling it that this is the point where we stop 
    
#     return n* factorial(n-1)

# n = int(input("Enter a nmber:"))
# print(f'The factorial of the number is: {factorial(n)}')
n = int(input("n:  "))
def fac(n):
    if (n==0 or n ==1):
        return 1
    return n * fac(n-1) 

r = fac(n)
print(r)
