# create a empty dict . allow 4 friends to enter thier favorite langauge as value anf ise key as thier names . assume that the names are unique.UnicodeDecodeError 


d = { }

friend1 = input("Enter your friend's name :-")
language = input("Enter your fav language:-")
d.update({friend1 : language})
friend2 = input("Enter your friend's name :-")
language = input("Enter your fav language:-")
d.update({friend2 : language})
friend = input("Enter your friend's name :-")
language = input("Enter your fav language:-")
d.update({friend : language})
friend = input("Enter your friend's name :-")
language = input("Enter your fav language:-")
d.update({friend : language})

print(d)


n = int(input("how many: "))

for i in range(n+1):
    key = input(f"key {i+1}: ")
    value = int(input(f"value {i+1}: "))
    d[key] = value
print(d)




