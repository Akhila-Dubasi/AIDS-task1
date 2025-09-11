from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Rectangle(Shape):
    def __init__(self, l, b):
        self.l = l
        self.b = b
    def area1(self):
        return self.l * self.b
class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14 * self.r * self.r
rec=Rectangle(4,5)
C=Circle(4)
print("Area of Rectangle",rec.area1())
print("Area of Circle",C.area())