marks = {
  "Satvik" : 100, # here satvik is key and 100 is the value
  "shashi" : 97, 
  "Raghav" : 26, 
  "rahul"  : 77,
}

print(marks.items())
print(marks.keys())
print(marks.values())
marks.update({"Vineet": 100})
marks.update({"Satvik" : 99} )
print(marks)


print(marks.get ("Satvik"))
print(marks["Satvik"])
# both upper ones looks like the same have same function 
# but they both are different cause when you enter a wrong a key it .get returns the "none" but [ ] value returns error.


print(marks.get("Satvik2"))  #returns none 
print(marks["Satvik"])       #retruns error

marks.popitem()
print(marks)


d = {}
n = int(input("how many keys: "))


# HOw to take the input of dictonary
for i in range(n):
    key = int(input(f"keys {i+1}: "))
    Value = int(input(f"value {i+1}: "))
    d[key] = Value
print(d)


