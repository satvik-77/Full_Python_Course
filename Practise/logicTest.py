# # def fun(inp=2, out=3):
# #     return inp * out


# # print(fun(out=2))

# dictionary = {'one': 'two', 'three': 'one', 'two': 'three'}
# v = dictionary['one']

# for k in range(len(dictionary)):
#     v = dictionary[v]

# print(v)

# tup = (1, 2, 4, 8)
# tup = tup[1:-1]
# tup = tup[0]
# print(tup)

# try:
#     value = input("Enter a value: ")
#     print(value/value)
# except ValueError:
#     print("Bad input...")
# except ZeroDivisionError:
#     print("Very bad input...")
# except TypeError:
#     print("Very very bad input...")
# except:
#     print("Booo!")

# print("a", "b", "c", sep="sep")

# x = 1 // 5 + 1 / 5
# print(x)


# y = 121
# x  = str(y)
# print(x)
# p = 0
# for i in x  :
#     p += i
# print(p)
    

# a = ["Flower", "Floor", "Flight"]
# str = ""
# for i in range(0, len(a)):
#     for j in a[i]:
#         str.(j)
# print(str)
# print(a[0])
# print(a[1:])


# a.sort()
# # print(a)

# a = ["Gooa", "Gone", "goiest"]

# prefix = ""

# for i in range(len(a[0])):
#     current_char = a[0][i]
#     match = True

#     for j in range(1, len(a)):
#         if i >= len(a[j]) or a[j][i] != current_char:
#             match = False
#             break

#     if not match:
#         break

#     prefix += current_char

# if prefix == "":
#     print("Not found")
# else:
#     print(prefix)

# for i in haystack:
#     for j in needle:
#         m = 0
#         while m>len(needle) and i== j:
#             print("0")
#             m+=1



# haystack = "gabfdgbad"
# needle = "sad"

# for i in range(len(haystack)):
#     if haystack[i:i+len(needle)] == needle:
#         print(i)
#         break
# else:
#     print(-1)



# ab = [1,3,4,5]
# t = 2
# if t in a:
#     print(a.index(t))
# else:
#     a.append(t)
#     a.sort()
#     print(a.index(t))


# a = "   hello world   "
# print(a.strip())
# l = a.split(",")
# print(l)
# yes = (l[-1])
# print(len(yes))
# print(f'The last word is {yes} with length {len(yes)}.')





# a = "({{[]}}[)"   
# if "()" in a:
#     print(True)
# elif "[]" in a :
#     print(True)
# elif '{}' in a:
#     print(True)
# else:
#     print(False)
# lst = []
# for i in a:
#     lst.append(i)
# print(stri)
# print(sorted(stri))
# print(stri.count("("))
# for i  in range(0,len(lst)-1):
#     if lst[i] != lst[i+1]:
#         print(False)
#         exit()
#     else:
#         print(True)
# for i in range(len(lst)):
#     if len[i] == lst[len(lst) - (i+1)]:
#         print(True)
#     else:
#         print(False)
# for i in range(len(lst) -1):
#     if lst[i] == lst[len(lst) - (i)]:
#         print(True)
# for i in a:
#     if i == "(" or i == "[" or i== "{":
#         lst.append(i)
# print(lst)




# a = [1,2,3,5,5]
# val = 5
# for i in a:
#     if i in a and  a.count(i) >1:  you can make set without needing of the set bildin fucntion 
#         a.pop(i)
# s = set(a)
# print(len(s))
# l = list(s)
# print(l)
# c = "_"
# ran = len(a) - len(s)
# print(ran)
# for i in range(1, ran+1):
#     l.append("y")
# print(l)
# for i in a:
#     if i == val:
#         a.remove(i)
# print(a)
# i = 0
# while i == val:
#     a.remove(i)
#     i+=1
# print(a)
# a = [a.remove(x) if x == val else x for x in a ]
# print(a)
# a1 = list(a)
# l = []
# for i in a1 :
#     if i is None:
#         a1.pop(i)
# print(a1)



# lst = []
# a = [0,0,1,1,1,2,2,3,3,4]
# a = [1,1,2]
# b = set(a)
# # print(b)  
# l = list(b)
# print(l)
# nums = [1,1,1,1]
# for i in nums:
#     if i in nums and  nums.count(i) >1:  
#         nums.remove(i)
# print(nums)

  


# nums1 = [1,2,3,0,0,0] 
# nums2 = [2,5,6]
# m = 3
# n = 3
# l1 = []
# l2 = []
# for i in range(0, m):
#     l1.append(nums1[i])
# for j in range(0, n):
#     l2.append(nums2[j]) 
# lst = l1 + l2
# lst = sorted(lst)
# print(lst)
# for i in range(m):
#     for j in range(0,n):
#         nums1[]
# for i in nums1:
#     for j in nums2:
#         if nums2[j] <n:
# nums = [1, 4, 5, 2, 6]
# for i in range(len(nums) - 1, -1, -1):   
#     if nums[i] > 3:
#         del nums[i]
# print(nums)
# del nums1[3:]
# # print(nums1)
# del nums2[3:]
# # print(nums2)
# for i in nums2:
#     nums1.append(i)
# print(nums1)




# a = "120"
# a += "1"
# print(a)
# a = int(a)
# print(a)
# b = a[::-1]
# print(b)
# a = a[::-1]
# l = list(a)
# for i in range(0,len(l)):
#     if l[0] == "-":
#         del l[0]       
# #     else:

# s = ""
# l1 = []
# x = str(x)
# l = list(x)
# if l[0] == "-":
#     l1.append(l[1:])
#     l1[0].reverse()
#     s += "-"
#     for i in l1[0]:
#         s += i
# else:
#     l1.append(l[0:])
#     l1[0].reverse()
#     for i in l1[0]:
#         s+= i
# print(int(s))



# s1 = ""
# s = "A man, a plan, a canal: Panama"
# l = list(s)
# l1 = []
# for i in l:
#     if i.isalpha():
#         l1.append(i)
# for i in l1:
#     s1 += i
# z = "".join(reversed(s1)).lower()
# if z == s1.lower():
#     print("WAhh sherrr")
# else:



















