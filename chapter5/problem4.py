s = set()

s.add(20)
s.add(20.0)
s.add('20')

print(s)  # it will print only two value 20 and '20'. cause it python treats both 20 and 20.0 equal 

print(len(s))