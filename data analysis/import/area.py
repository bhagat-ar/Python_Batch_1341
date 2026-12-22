import shape
radius= eval(input("enter radius:"))
area= shape.pi*radius**2
print("area of circle is :", area)

from shape import area_rec, Square
print("area of square :",area_rec(100,40))

s1= Square(30)
print("area of square :", s1.area())
print("perimeter of square :",s1.perimeter())