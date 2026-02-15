# Task 1: Calculate Factorial Using a Function

def factorial(number):
    fact = 1
    if number < 0:
        print("Enter a Non-Negative Number.")
        return None
    elif number == 0 or number == 1:
        return 1
    else:
        for i in range(1, number + 1):
            fact *= i
        return fact
    
num = int(input("Enter a Number: "))
result = factorial(num)

if result is not None:
    print("Factorial of", num, "is", result)