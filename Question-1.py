# Classes and Objects in Python: Calculate the Area of a Circle

import math

radius = float(input("Enter the radius of the circle: "))

class cse:
    def mech(self, r):
        area = math.pi * r * r
        print("Area of the circle:", round(area, 2))

obj = cse()
obj.mech(radius)
