# Simple multiplication program
# Ask the user for the first number 
num1 = float(input("Enter the first number: "))
# Ask the user for the second number
num2 = float(input("Enter the second number: "))
#Ask for the operation
operation = input("Enter the operation(use * for multiplication): ")
# Check if the oparation is multiplication
if operation == '*':
    result = num1 * num2
    print("The result of", num1, "*", num2, "is:", result)
else:
    print("Invalid operation. please use '*' for multiplication.")