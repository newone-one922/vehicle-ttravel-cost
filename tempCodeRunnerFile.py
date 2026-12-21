import math
class Circle:
    def __init__(self, r): self.r = r
    def area(self): return math.pi * self.r ** 2
    def perimeter(self): return 2 * math.pi * self.r
class Rectangle:
    def __init__(self, l, b): self.l, self.b = l, b
    def area(self): return self.l * self.b
    def perimeter(self): return 2 * (self.l + self.b)
class Square:
    def __init__(self, side): self.side = side
    def area(self): return self.side ** 2
    def perimeter(self): return 4 * self.side
def display_shape(shape):
    print("Area:", round(shape.area(), 2))
    print("Perimeter:", round(shape.perimeter(), 2))
circle = Circle(float(input("Circle radius: ")))
rectangle = Rectangle(float(input("Rectangle length: ")),
                      float(input("Rectangle breadth: ")))
square = Square(float(input("Square side: ")))
for shape in [circle, rectangle, square]:
    display_shape(shape)