'''
Write a program to check grade based on marks (A, B, C, Fail)
'''

num =int(input("Enter the num"))

if num >= 80:
    print("Achieved Grade A")
elif num >= 60:
    print("Achieved Grade B")
elif num >= 35 :
    print("Achieved Grade C")
else :
    print("Failed in Exam")