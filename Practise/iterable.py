# n = input("values: ")
# a = list(map(int,n.split()))
# b = []
# for i in a:
#     if i > 50:
#         n = i - 10
#         b.append(n)
#     else:
#         b.append(i)
# print(b)


# n = int(input("enter the number of city: "))
# d = {}

# for i in range(n):
#     key = input(f"enter the city name{i}: ")
#     value = int(input("temperature: "))
#     if value > 50:
#         d[key] = value
#     print(d)


# d = {}
# n = int(input("how many product:"))
# for i in range(n):
#     key = input("product:")
#     value = int(input("price:"))
#     if value >= 500 :
#         dis = value*0.20
#         fvalue = value - dis
#         d[key] = fvalue
#     else:
#         d[key] = value
# print(d)

# d = {"a": 1, "b": 2}
# d["a"] = d["a"] + 5
# print(d)

# n = input("enter you name:")
# m = n.split(",")
# l1 = []
# for i in m :
#     l = [x for x in i]
#     for j in l:
#         if "i" in l and "a" in l:
#             l1.append(i)
#             break   
# print(l1)

# n = input("enter you name:")
# m = n.split(",")
# l1 = []
# for i in m :
#     l = [x for x in i]
#     l2 = str(l)
#     for j in l2:
#         if "i" in j and "a" in j:
#             l1.append(j)
#             break

# print(l1)


#Question
# You are given a string consisting of lowercase letters.
# Write a recursive function that returns the number of times the substring "hi" appears in the string, 
# without using loops, .count(), or slicing more than one character at a time.
# Rules (non-negotiable)
# ❌ No for, while
# ❌ No .count()
# ❌ No helper libraries
# ✅ Only recursion
# ✅ You may inspect at most two characters per call


# s = input("give me your string: ")
# lst = s.split()
# sub = "hi"
# if sub in s:
#     print("fuck off")
# else:
#     print("not found")

# count = 0
# def check(s):
#     if s == "":
#         return 0
#     if sub in s:
#         count+=1 
#     else:
#         print("not found")
    
# check(s)


# n = input()

# if n == n[::-1]:
#     print("ohhh yes")
# else:
#     print("fuck off")


# lst = [1,23,54,5,6,7,77,886]
# l = []
# for i in range(len(lst)-1, 0, -1):
#     m = lst[i]
#     l.append(m)
# l.append(lst[0])
# print(l) 


# n  = int(input())
# a,b = 0,1
# for i in range(n):
#     print(a, end="")
#     a,b = b, a+b


# s = 5555555555555
# s = str(s)
# b = list(map(int, s))
# b = sum(b)
# if b <10:
#     print(b)
# else:
#     c = str(b)
#     lst = list(map(int, c))
#     d = sum(lst)
#     print(b)
#     print(d)












