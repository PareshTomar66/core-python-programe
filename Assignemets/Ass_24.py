'''
Write a program to check exam reasult (Distinction,First class,Pass,Fail).
'''
num = int(input("Enter The Number ="))

if num >= 90 and num <= 100:
    print("Distinction")
elif num >= 60 and num <= 89:
    print("First Class")
elif num >= 40 and num <= 59:
    print("pass")
else :
    print("Fail")