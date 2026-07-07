def cube(a):
    return (a*a*a)
def user(a):
    if a%3==0:
        result=cube(a)
        print(f"The cube of {a} is {result}.")
    else:
        print(f"{a} is not divisible by 3.")

number = int(input("Enter a number: "))
user(number)