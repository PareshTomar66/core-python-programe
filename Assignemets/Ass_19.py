'''
Write a program to print the day name based on day number (1—7).
'''

num = int (input("Enter the number betn 1 to 7 ="))

match num :
    case 1:
        print("Mon")
    case 2:
        print("Tue")
    case 3:
        print("Wed")
    case 4:
        print("Thu")
    case 5:
        print("Fri")
    case 6:
        print("Sat")
    case 7:
        print("Sun")
    case _:
        print("invalid input")

