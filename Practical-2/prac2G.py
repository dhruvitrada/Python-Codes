#WAP to check whether three sides forms a triangle or not.
a = float(input("Enter a :"))
b = float(input("Enter b :"))
c = float(input("Enter c :"))

print ("a = " ,a, "\nb = " ,b, "\nc = ",c)

if a+b>c and b+c>a and a+c>b :
    print ("Triangle can be made ")
else :
    print ("Triangle can't be made ")


# Output :
# Enter a :3
# Enter b :4
# Enter c :5
# a =  3.0 
# b =  4.0 
# c =  5.0
# Triangle can be made 