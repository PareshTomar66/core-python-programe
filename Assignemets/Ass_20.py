num = int(input("Enter The num between 1 to 100 ="))

if num >= 60 and num <= 100:
    print("Ticket Price is 100$.")
elif num >=  40 and num <= 59:
    print("Ticket Price is 200$.")
elif num >= 18 and num <= 39:
    print("Ticket Price is 500$.")
else :
    print("Ticket price is 50$.")