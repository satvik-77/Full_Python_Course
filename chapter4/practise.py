def find_largest(x, y, z):
    
      match (x, y, z):
        # All three numbers equal
        case (a, b, c) if x == y == z:
            print(x)

        # Two numbers equal and largest
        case (a, b, c) if x == y and x > z:
            print(x)
        case (a, b, c) if x == z and x > y:
            print(x)
        case (a, b, c) if y == z and y > x:
            print(y)
        
        # All different
        case (a, b, c) if x > y and x > z:
            print(x)
        case (a, b, c) if y > x and y > z:
            print(y)
        case (a, b, c) if z > x and z > y:
            print(z)

        # Fallback
        case _:
            print("Invalid input")
         
    
a = 20
b = 20
c = 15
find_largest(a, b, c)