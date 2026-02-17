s1 = {1, 23, 434, 4 , 45}
s2 = {34, 45 , 5 , 324 , 4, 1}

print(s1.intersection(s2)) #it will select the valur that both the sets have in common

print(s2.union(s1)) # in result you can see that there is no repetion there or is it? 
# the upper union thing unites the both sets you have mentioned

print(s1 - s2)   #this can also be written in form of print(s1.difference(s2))
#when you substract any two given sets the first set you're substracting the value from will showned , the only value will showned that are not in the second set . easy pzy :)
print(s2 - s1)

print({1}.issubset(s1)) #will return true cause {1} is subset of the s1 . :)
print({1,4}.issuperset(s1))  

