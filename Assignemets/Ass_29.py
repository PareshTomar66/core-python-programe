'''
 Write a program to check blood donation eligibility based on age and weight.
'''

age = int(input("Enter Your age ="))
weight = float(input("Enter Your Weight ="))

if age >= 20 and age <=50 and weight >=50 and weight <= 100 :
    print("Cogratulationsss ! You Are Eligible For Blood Donation.")
else :
    print(" your Not Eligible.")
    