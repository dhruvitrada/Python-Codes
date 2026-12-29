#WAP to swap the value of two variables.
a = float(input("Enter Num1 :" ))
b = float(input("Enter Num2 :" ))

print ("a = " ,a, "and b = " ,b,)
a,b = b,a
print ("a = " ,a, "and b = " ,b,)

# Output : 
# Enter Num1 :3
# Enter Num2 :2
# a =  3.0 and b =  2.0
# a =  2.0 and b =  3.0