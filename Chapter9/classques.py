class Rectangle:
        
        def __init__(self,length, width):
            self.length = length
            self.width = width
        def area(self):
            a = self.width *  self.length
            return a
        def peri(self):
            a = 2*self.length
            b = 2*self.width
            p =  a + b
            return p
    
        def check(self):
             if self.length == self.width:
                  return True
        
length = int(input("l: "))
width = int(input("w:"))

sqr = Rectangle(length, width)
print(sqr.area())
print(sqr.peri())
print(sqr.check())