#Write a program to Solve a quadratic equation ax2+bx+c=0.
print ("Enter a,b,c for equation : ax2 +bx +c =0")
a = float(input("Enter a :"))
b = float(input("Enter b :"))
c = float(input("Enter c :"))

print ("a = " ,a, "\nb = " ,b, "\nc = ",c)

m = (-b + (((b**2)-(4*a*c))**0.5))/(2*a)
n = (-b - (((b**2)-(4*a*c))**0.5))/(2*a)

print ("Roots are : m = " ,m, "   |   n = " ,n)


# Output : 
# Enter a,b,c for equation : ax2 +bx +c =0
# Enter a :1
# Enter b :-2
# Enter c :1
# a =  1.0 
# b =  -2.0 
# c =  1.0
# Roots are : m =  1.0    |   n =  1.0
# Enter a,b,c for equation : ax2 +bx +c =0
# Enter a :1
# Enter b :5
# Enter c :6
# a =  1.0 
# b =  5.0 
# c =  6.0
# Roots are : m =  -2.0    |   n =  -3.0