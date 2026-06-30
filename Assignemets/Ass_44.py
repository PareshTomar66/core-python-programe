'''
Write a program to check traffic signal actions using match case.
'''


Traffic_signal_Actions= int(input("Enter The Number ="))

match Traffic_signal_Actions:
    case 1:
        print("Red light = Stop immediately.")
    case 2:
        print("Yellow light = slow Down.")
    case 3:
        print("Green light = You Can Go.")
    case _:
        print("ivalid ")