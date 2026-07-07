#Take 2 imputs from the user bill amount and tip percentage. create a function to calculate which has 2 arguments that are tkaen form the user.

def amount(a,b):
    total=a+((b/100)*a)
    print(f"The total cost is {total}")
billamount=float(input("Enter a bill amount: "))
tippercentage=float(input("Enter a tip percentage: %"))
amount(billamount,tippercentage)