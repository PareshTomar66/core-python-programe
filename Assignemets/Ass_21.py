'''
Write a program to find the smallest of three numbers.
'''

num1 = int(input("Enter The Number =")) 
num2 = int(input("Enter The Number ="))
num3 = int(input("Enter The Number ="))
if num1 < num2 and num1 < num3:
    print("num1 is smallest")
elif num2 < num1 and num2 < num3:
    print("num2 is smallest")
else :
    print("num3 is smallest")