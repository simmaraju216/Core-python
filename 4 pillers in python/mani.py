from abc import ABC, abstractmethod
import math
from itertools import product


class Polygon(ABC):
    def __init__(self,sides_lengths,num_sides):
        self.sides_lengths=sides_lengths
        self.num_sides=num_sides
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def __repr__(self):
        return self.sides_lengths

class Trangle(Polygon):
    def __init__(self,side_lengths):
        super().__init__(side_lengths,3)
        self._perimeter=self.perimeter()
        self._area=self.area()

    def perimeter(self):
        return sum(self.sides_lengths)

    def area(self):
        s=sum(self.sides_lengths)/2
        product=s
        for side in self.sides_lengths:
            product=product*(s-side)
        return math.sqrt(product)


class Quadrilateral(Polygon):
    def __init__(self, side_lengths):
        super().__init__(side_lengths,4 )
        self._perimeter = self.perimeter()
        self._area = self.area()
    def perimeter(self):
        return sum(self.sides_lengths)
    def area(self):
        s=sum(self.sides_lengths)/2
        product=s
        for side in self.sides_lengths:
            product=product*(s-side)
        return math.sqrt(product)

class Pentagon(Polygon):
    def __init__(self,side_lengths):
        super().__init__([side_lengths]*5,5)
        self._perimeter = self.perimeter()
        self._area = self.area()
    def perimeter(self):
        return self.sides_lengths[0]*5
    def area(self):
        a=self.sides_lengths[0]
        return (math.sqrt(5*(5+2*math.sqrt(5)))*a*a)/4
t=Trangle([1,2,3])
print("perimeter:",t.perimeter())
print("area :",t.area())

q=Quadrilateral([1,1,1,1])
print("perimeter:",q.perimeter())
print("area :",q.area())

p=Pentagon(1)
print("perimeter:",p.perimeter())
print("area :",p.area())