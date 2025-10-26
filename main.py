#   Author: Brandon S.
#   Project Start: 2025-10-26
#   Project: Py3 Calc, w/ sqr rt & exp

import math
 
def calculator():
    """
    A simple calculator that handles multiple numbers, exponents, and roots.
    """
    result = None
    first_input = True
 
    while True:
        if first_input:
            try:
                num_str = input("Enter a number (or 'exit' to quit): ")
                if num_str.lower() == 'exit':
                    break
                result = float(num_str)
                first_input = False
            except ValueError:
                print("Invalid input. Please enter a valid number.")
                continue
 
        operation = input("Enter an operation (+, -, *, /, **, sqrt, cbrt, exit): ").lower()
 
        if operation == 'exit':
            break
 
        if operation in ('+', '-', '*', '/'):
            try:
                num_str = input("Enter the next number: ")
                next_num = float(num_str)
            except ValueError:
                print("Invalid input. Please enter a valid number.")
                continue
 
            if operation == '+':
                result += next_num
            elif operation == '-':
                result -= next_num
            elif operation == '*':
                result *= next_num
            elif operation == '/':
                if next_num == 0:
                    print("Error: Division by zero.")
                    continue
                result /= next_num
        elif operation == '**':
            try:
                exponent_str = input("Enter the exponent: ")
                exponent = float(exponent_str)
                result **= exponent
            except ValueError:
                print("Invalid input. Please enter a valid exponent.")
                continue
        elif operation == 'sqrt': # Square root
            if result < 0:
                print("Error: Cannot calculate square root of a negative number.")
                continue
            result = math.sqrt(result)
        elif operation == 'cbrt': # Cube root
            result = result**(1/3)
        else:
            print("Invalid operation. Please try again.")
            continue
 
        print(f"Current result: {result}")
 
    print("Calculator exited.")
 
if __name__ == "__main__":
    calculator()
