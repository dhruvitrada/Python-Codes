
#WAP to validate the date in dd-mm-yyyy format. 
d = int(input("Enter date :"))
m = int(input("Enter month :"))
y = int(input("Enter year :"))

print("date =", d, "\nmonth =", m, "\nyear =", y)

if y > 0 and y <= 2026:

    if m == 2:
        if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
            if d >= 1 and d <= 29:
                print("date =", d, "/", m, "/", y)
            else:
                print("Invalid!!")
        elif d >= 1 and d <= 28:
            print("date =", d, "/", m, "/", y)
        else:
            print("Invalid!!")

    elif m in [1,3,5,7,8,10,12] and d >= 1 and d <= 31:
        print("date =", d, "/", m, "/", y)

    elif m in [4,6,9,11] and d >= 1 and d <= 30:
        print("date =", d, "/", m, "/", y)

    else:
        print("Invalid!!")

else:
    print("Invalid!!")


# Output : 
# Enter date :18
# Enter month :10
# Enter year :2007
# date = 18 
# month = 10 
# year = 2007
# date = 18 / 10 / 2007