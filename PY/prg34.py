import math 

class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return self.length * self.width
    def parameter(self):
        return 2*(self.length + self.width)
    def diagonal(self):
        return math.sqrt(self.length**2 + self.width**2)



     
r1=Rectangle(10,20)
r2=Rectangle(40,30)
print(f"area is :{r1.area()}")    
print(f"parameter is :{r1.parameter()}")   
print(f"diagonal is :{r2.diagonal()}")  