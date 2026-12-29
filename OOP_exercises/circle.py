#Create a class "Circle" with the following characteristics:
# An attribute radius
# A method get_area that returns its area.
from math import pi

class Circle():
    def __init__(self, radius):
        self.radius=radius

    def get_area(self):
        return ((self.radius**2)*pi)

def main():
    my_circle_1=Circle(1)
    my_circle_2=Circle(2)
    my_circle_3=Circle(3)

    print(f"Circle radius {my_circle_1.radius} area is: {my_circle_1.get_area()}")
    print(f"Circle radius {my_circle_2.radius} area is: {my_circle_2.get_area()}")
    print(f"Circle radius {my_circle_3.radius} area is: {my_circle_3.get_area()}")

if __name__=="__main__":
    main()