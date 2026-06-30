'''
PROGRAM FOR ADDITION OF FIRST NUMBER AND LAST NUMBER 
'''

NUM = 1234

last_digit= NUM % 10

first_digit= NUM // 100

result = first_digit + last_digit
print("the addition of Numbers =", result)


'''
PROGRAM TO PRINT REVERSE NUMBERS  WITHOUT USING ANY LOOP
'''

NUM = 6789
F_NUM = NUM % 10
S_NUM = NUM % 100 // 10 
T_NUM = NUM % 1000 // 100
FR_NUM= NUM % 10000 // 1000
REV = str (F_NUM) + str (S_NUM) + str (T_NUM) + str (FR_NUM)
print(REV)