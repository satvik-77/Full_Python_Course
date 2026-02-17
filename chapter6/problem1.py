a = int(input("Enter a number:-"))
b = int(input("Enter a number:-"))
c = int(input("Enter a number:-"))
d = int(input("Enter a number:-"))

if a>b and a>c and a>d:
    print(a)
elif b>a and b>c and b>d:
    print(b)
elif c>a and c>b and c>d :
    print(c)
elif d >a and d>b and d>c :
    print(d) 
else :
    print("invalid program")           
# result = max(a,b, c, d)
# print(result)
