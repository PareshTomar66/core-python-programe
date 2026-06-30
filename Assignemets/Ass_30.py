''' Write a program to check the type of number (single, double, or three digit).'''

num = int(input("Enter The Value ="))

if num <= 9 and num >= 1 :
    print("single Digit")
elif num <= 99 and num >= 10 :
    print("Double digit")
elif num <= 999 and num >= 100 :
    print("Three digit")
else :
    print("ivalid input")