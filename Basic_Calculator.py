# Assignment Instructions:

# Basic Calculator Program

# Create a simple Python program that asks the user to input two numbers and a mathematical operation (addition, subtraction, multiplication, or division).
# Perform the operation based on the user's input and print the result.
# Example: If a user inputs 10, 5, and +, your program should display 10 + 5 = 15.



print("Welcome to the Basic Calculator Program")

# Get user inputs
first_digit = float(input("Enter your first number: "))
second_digit = float(input("Enter your second number: "))
operator = input("Enter the operation you want to perform (+, -, * or /): ")

# Perform calculation
if operator == '+':
    result = first_digit + second_digit
elif operator == '-':
    result = first_digit - second_digit
elif operator == '*':
    result = first_digit * second_digit
elif operator == '/':
    if second_digit != 0:
        result = first_digit / second_digit
    else:
        result = "Error: Division by zero is not allowed."
else:
    result = "Invalid operator. Please use +, -, * or /."

# Display result
print("Result:", result)