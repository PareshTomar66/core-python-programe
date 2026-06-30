''' Write a program to check whether a student passed all subjects'''

# marks = int(input("Enter The Number ="))
# passing_criteria = ("35")

# if marks >= passing_criteria :
#     print("Student Passed All Subjects.")
# else :
#     print("Student Failed  in Exam.")

sub1 = int(input("Enter The Number ="))
sub2 = int(input("Enter The Number =")) 
sub3 = int(input("Enter The Number ="))

passing_criteria =int(input("Passing Numbers ="))

if sub1 >= passing_criteria and sub2 >= passing_criteria and sub3 >= passing_criteria :
    print("Student Passed All Subjects.")
else :
    print("Student Failed All Subjects.")
    