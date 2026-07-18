import math

radius=int(input("Enter the radius of the circle: "))
area=3.14*radius*radius
print("The area of the circle is:", area)

length=int(input("Enter the length of the rectangle: "))
breadth=int(input("Enter the breadth of the rectangle: "))
area_rectangle=length*breadth
print("The area of the rectangle is:", area_rectangle)

side=int(input("Enter the side of the square: "))
area_square=side*side
print("The area of the square is:", area_square)

length=int(input("Enter the length of the triangle: "))
breadth=int(input("Enter the breadth of the triangle: "))
area_triangle=0.5*length*breadth
print("The area of the triangle is:", area_triangle)

length=int(input("Enter the length of the hexagon: "))
area_hexagon=(3*math.sqrt(3)*length*length)/2
print("The area of the hexagon is:", area_hexagon)

length=int(input("Enter the length of the pentagon: "))
area_pentagon=1.72*length*length
print("The area of the pentagon is:", area_pentagon)