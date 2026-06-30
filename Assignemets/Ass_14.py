'''
Write a program to check whether a given character is uppercase or lowercas
'''

char = input("Enter the character =")

if char.isupper():
    print("The character is in Upper case")
elif char.islower():
    print("The character is in Lower case")
else : 
    print("digits not allowed ")