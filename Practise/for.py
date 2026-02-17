# for i in range(1,6):
#     print(i)

# for num in range(1,6):
#     print(num**2)


# for i in range(1,11):
#     if i %2==0:
#         print(i, end=" ")
#     else:
#             continue


# total = 0
# for i in range(1,11):  
#     total += i
# print(total)


w = "Python"
for i in range(len(w)-1, -1, -1) :
    print(w[i], end=" ")



# w = "education"
# count = 0
# v = "aieou"
# for i in w:
#     if i in v :
#         count += 1
#     else:
#         continue
# print(count)

# a = 0
# b = 1
# print(a,b ,end=" ")
# for i in range(0,11):
#     nxt = a +b 
#     a,b = b, + nxt 
#     print(nxt, end=" ")

# a = 1
# n = 5
# for i in range(1,n+1):
#     # print(i)
#     a *= i
# print(a)
# n = 7
# for i in range(1,n+1):
    
#     if n % i ==0:
#         print(" prime")
#     elif n % i != 0 :
#         print("not prime number")


# Check if a number is prime or not
# Ask the user for input
# num = int(input("Enter a number: "))

# Prime numbers are greater than 1
# if num > 1:
#     # Check for factors
#     for i in range(2, num):
#         if num % i == 0:
#             print(num, "is not a prime number")
#             break
#     else:
#         # This runs only if the loop didn't break
#         print(num, "is a prime number")
# else:
#     print(num, "is not a prime number")



# n = 26
# if n >1: 
#     for i in range(2,n):
#         if n %i==0:
#             print("not a prime")
#             break
#         else:
#             print(n, "is prime")
#             break
# else:
#     print("enter number greater than 1 ")

# n = int(input("n"))
# m = int(input("m"))
# def sum(n,m):
#     return n +m
# r = sum(n,m)
# print(r)

# n = int(input("enter the number: "))
# for i in range(n+1):
#     for j in range(0,i):
#         print("*", end="")
#     print(" ")


# n = int(input("enter the number: "))
# for i in range(1,n+1):
#     print(" " * (n-i), end="")
#     print("*" * (2*i - 1))
# for i in range(n-1, 0, -1):
#     print(" " * (n-i), end="")
#     print("*" * (2*i - 1))

    

# n = int(input("Enter the number: "))
# for i in range(1, n + 1):
#     print(" " * (n - i), end="")   # stay on same line
#     print("*" * (2*i - 1))         # then jump to next line
# for i in range(n - 1, 0, -1):
#     print(" " * (n - i), end="")   # stay on same line
#     print("*" * (2*i - 1))




# s = int(input("enter the n number stops:  "))
# pasen = 0
# for i in range(1,s+1):
#     pasen += 8
#     pasen -= 3
#     if i % 5 == 0 :
#         pasen -= 3
#         pasen += 10
# print(pasen)

# n = 538 
# m = n % 10 #
# p = n // 10 
# q = p % 10 #
# r = p // 10 # 
# print(m+q+r)    

# def sum(n):
#     if n == 0:
#         return 0
#     elif n < 10:
#         return n
#     else:  
#         return (n % 10) + sum(n // 10) 
# n = int(input())
# print(sum(n))


# n = input("Enter the number: ")
# c = ""
# for i in n:
#     c = i + c
# print(c)

# n = int(input("how many: "))
# d = {}
# for i in range(1,n+1):
#     key = input(f"key{i}:")
#     value = input(f"value{i}:")
#     d[key] = value
# print(d)

# lst = [12,34,5,23,452,32345,534,23]
# m = (max(lst))
# l = []
# for i in lst:
#     if i < m :
#         l.append(i)
# print(max(l))


# n = int(input("enter the digit: "))
# total = 0
# def even():
#     if n == 0:
#         return 0
#     elif n<10 and n % 2 == 0:
#         return n 
#     else:
#         return


        









