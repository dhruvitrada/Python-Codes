# WAP to find maximum of three numbers.
a = float(input("Enter a :"))
b = float(input("Enter b :"))
c = float(input("Enter c :"))

print ("a = " ,a, "\nb = " ,b, "\nc = ",c)

if a>b and a>c :
    print("a is max : " ,a)
elif b>a and b>c :
    print("b is max : " ,b)
else :
    print ("c is max : " ,c)


# Output :
# Enter a :5
# Enter b :7
# Enter c :9
# a =  5.0 
# b =  7.0 
# c =  9.0
# c is max :  9.0