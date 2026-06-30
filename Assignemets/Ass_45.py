'''
Write a program to print menu-based food selection using match case.
'''
  


while True:
    print("\n-----------------Menu---------------")
    print("1). Masala Dosa -  rs 45")
    print("2). Pizza - rs 99 ")
    print("3). Burger - rs 105")
    
    choice = int(input("Enter The choice Betn 1 to 3 "))
    match choice:
        case 1 :
            Qty = int(input("You Selected Masala Dosa , Enter Quantity ="))
            print("Total Bill = {}")            

