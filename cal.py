#Basic Calculator Program

#Create a simple Python program that asks the user to input two numbers and a mathematical operation (addition, subtraction, multiplication, or division).
#Perform the operation based on the user's input and print the result.
#Example: If a user inputs 10, 5, and +, y_our program should display 10 + 5 = 15.

first_number = input("Enter the first number: ")
second_number = input("Enter the second number: ")
operation = input("Enter the operation (+, -, *, /): ")
#Perform the operation based on user input
# if the operation is addition
if operation == '+':
    result = float(first_number) + float(second_number)
    print(f"{first_number} + {second_number} = {result}")
# if the operation is subtraction
elif operation == '-':
    result = float(first_number) - float(second_number) 
    print(f"{first_number} - {second_number} = {result}")
elif operation == '*':
    result = float(first_number) * float(second_number)
    print(f"{first_number} * {second_number} = {result}")
elif operation == '/':
    # Check for division by zero
    if float(second_number) != 0:
        result = float(first_number) / float(second_number)
        print
    else:
        # Handle division by zero error
        result = "Error: Division by zero is not allowed."
        print(result)
else:
    result = "Error: Invalid operation."
    print(result)