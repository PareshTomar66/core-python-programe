'''Write a program to print weekday name using match case.'''

Weekday_num= int(input("Enter week No ="))

match Weekday_num:
    case 1:
        print("Mon")
    case 2:
        print("Tue")
    case 3:
        print("Wed")
    case 4:
        print("Thur")
    case 5:
        print("Fri")
    case 6:
        print("Sat")
    case 7:
        print("Sun")
    case _:
        print("ivalid input")