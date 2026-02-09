def addition():
    # Take input for two numbers
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    # Calculate total and print it out
    total = num1 + num2
    print(f"The total of {num1} and {num2} is {total}.")

def subtraction():
    # Take input for two numbers
    num1 = float(input("Enter the first number (subtractor): "))
    num2 = float(input("Enter the second number: "))

    # Calculate difference and print it out
    difference = abs(num1 - num2)
    print(f"The absolute value of {num1} minus {num2} is {difference}.")