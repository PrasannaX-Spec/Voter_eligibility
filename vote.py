# program to check voter eligibility based on age
age=int(input("Enter your age: "))
if age >0:
    if age>=18:
        print("You are eligible to vote")
    else:
        print("You are not eligible to vote")
else:
    print("Invalid Input! Please re-enter your age")