#PART B -15 Shape area and perimeter using polymorphism
import math

class shape:
    def area(self):
        pass
    def perimeter(self):
        pass

class rectangle(shape):
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return self.length*self.width
    def perimeter(self):
        return 2*(self.length+self.width)

class circle(shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return math.pi*self.radius**2
    def perimeter(self):
        return 2*math.pi*self.radius
    
class triangle(shape):
    def __init__(self,side1,side2,side3):
        self.side1=side1
        self.side2=side2
        self.side3=side3
    def area(self):
        s=(self.side1+self.side2+self.side3)/2
        return math.sqrt(s*(s-self.side1)*(s-self.side2)*(s-self.side3))
    def perimeter(self):
        return self.side1+self.side2+self.side3

shapes =[]
shapes.append(rectangle(float(input("Enter length of rectangle: ")), float(input("Enter width of rectangle: "))))
shapes.append(circle(float(input("Enter radius of circle: "))))
shapes.append(triangle(float(input("Enter side 1 of triangle: ")), float(input("Enter side 2 of triangle: ")), float(input("Enter side 3 of triangle: "))))

for shape in shapes:
    print(f"Area: {shape.area()}")
    print(f"Perimeter: {shape.perimeter()}")