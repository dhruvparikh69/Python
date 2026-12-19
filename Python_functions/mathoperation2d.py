import math

# 1.circle 

def circle():
    radius = float(input("Enter radius:"))

    area = math.pi * radius **2
    circumference = 2 * math.pi*radius

    print("\n---Circle---")
    print("Area = ", area)
    print("Circumference =", circumference)

# 2.square

def square():
    side = float(input("Enter side:"))
    area = side **2
    perimeter = 4 * side

    print("\n--- Square ---")
    print("Area =", area)
    print("Perimeter =", perimeter)

# 3.rectangle

def rectangle():
    length = float(input("Enter lengt:"))
    width = float(input("Enter width:"))

    area = length * width
    perimeter = 2 * (length + width)

    print("\n--- Rectangle ---")
    print("Area =", area)
    print("Perimeter = ", perimeter)

# 4.Triangle
def triangle():
    base = float(input("Enter base:"))
    height = float(input("Enter height:"))

    area = 0.5 * base * height

    print("\--- Triangle ---")
    print("Area =", area)
    