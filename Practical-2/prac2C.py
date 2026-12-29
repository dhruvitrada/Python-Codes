# WAP to check whether a year is leap year or not.
y = float(input("Enter year :"))
if y%4==0 or y%400==0 :
    print("Leap Year")
elif y%100!=0 :
    print ("Not leap Year")


# Output :
# Enter year :2024
# Leap Year
# Enter year :2026
# Not leap Year