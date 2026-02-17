n = int(input("Enter a number for evluating its multiplication table:-"))

for i in range(1, 11):
    mult = (f"{n} * {11-i} = {n * (11 - i)}")
    print(mult)