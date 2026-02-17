#  methods of list to useful , here we can see we change the list 
#  whereas in string when we change it made up the whole different string :-

numeric_list = [3, 343 , 67, 34 ,676, 1, 45 ]
numeric_list.sort()
print(numeric_list)
numeric_list.reverse()
numeric_list.insert(4 , 500) #insert the number 500 such as it's becomes the 4th index
print(numeric_list[2:5])
print(numeric_list[-1] ) # last element of any list 
numeric_list.pop(2)
print(numeric_list.count(676)) #it tells how many any value has been repeated inthe list 
numeric_list.remove(34)

print(numeric_list)

nums = [10, 20, 30, 20]
nums = [99 if x == 20 else x for x in nums]  # by this you can remove the element without any indexing
print(nums)

