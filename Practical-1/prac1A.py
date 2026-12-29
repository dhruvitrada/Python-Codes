# WAP to calculate area and perimeter of the square. 
a = float(input("Enter side of square : "))
r = float(input("Enter radius of circle : "))
l = float(input("Enter length of rectangle : "))
b = float(input("Enter width of rectangle : "))

print ("a = ",a)
print ("r = ",r)
print ("l = ",l, " and w = ",b)

print ("Area of square = ", a*a)
print ("Perimeter of square = " ,4*a)

print ("Area of circle = ", 3.14*r*r)
print ("Perimeter of circle = " ,2*3.14*r)

print ("Area of rectangle = ", l*b)
print ("Perimeter of square = " ,2*(l+b))

# Output : 
# Enter side of square : 4
# Enter radius of circle : 4
# Enter length of rectangle : 5
# Enter width of rectangle : 6
# a =  4.0
# r =  4.0
# l =  5.0  and w =  6.0
# Area of square =  16.0
# Perimeter of square =  16.0
# Area of circle =  50.24
# Perimeter of circle =  25.12
# Area of rectangle =  30.0
# Perimeter of rectangle =  22.0