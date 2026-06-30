'''
Write a program to check month name based on month number.
'''
num = int (input("Enter The Number Betn 1 to 12 ="))

match num:
    case 1:
        print("January.")
    case 2:
        print("February.")
    case 3:
        print("March.")
    case 4:
        print("April.")
    case 5:
        print("May.")
    case 6:
        print("June.")
    case 7:
        print("July.")
    case 8:
        print("August.")
    case 9:
        print("September.")
    case 10:
        print("Octomber.")
    case 11:
        print("November.")
    case 12:
        print("December.")
    case _:
        print("Invalid input.")