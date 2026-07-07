def factorial(a):
    answer=1
    for i in range(1,a+1):
        answer=answer*i
    print(f"The factorial of {a} is {answer}.")
userinput=int(input("Enter a number: "))
factorial(userinput)