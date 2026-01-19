# ===========================
# IMPORTS
# ===========================

import math


# ===========================
# HELPER FUNCTION
# ===========================

def parse_number(input_string):
    """Convert user input to float, supporting 'pi' and 'π' symbols."""
    if input_string.lower().strip() == 'pi' or input_string.strip() == 'π':
        return math.pi
    return float(input_string)


# ===========================
# CALCULATOR FUNCTION
# ===========================

def calculate():
    """Performs continuous calculations with multiple operations."""
    try:
        user_input_one = input("\nEnter first number: ")
        result = parse_number(user_input_one)
        print(f"Starting value: {result}\n")
        
        while True:
            operation = input("Enter operation (+, -, *, /) or 'done' to finish: ")
            
            # Check if user wants to finish
            if operation.lower() == 'done':
                break
            
            # Validate operator
            if operation not in ['+', '-', '*', '/']:
                print("❌ Error: Invalid operator. Please enter +, -, *, or /\n")
                continue

            user_input_two = input("Enter next number: ")
            val_two = parse_number(user_input_two)
            
            # Perform calculation based on operator
            if operation == '+':
                result = result + val_two
            elif operation == '-':
                result = result - val_two
            elif operation == '*':
                result = result * val_two
            elif operation == '/':
                if val_two != 0:
                    result = result / val_two
                else:
                    print("❌ Error: Division by zero. Please enter a non-zero number.\n")
                    continue
            
            print(f"→ Current result: {result}\n")
        
        return result
    
    except ValueError:
        print("❌ Error: Please enter valid numbers only.\n")
        return None


# ===========================
# MAIN PROGRAM LOOP
# ===========================

def main():
    """Main program loop for the calculator."""
    print("\n" + "="*40)
    print("       CALCULATOR       ")
    print("="*40)
    
    while True:
        result = calculate()
        
        if result is None:
            continue
        
        print("\n" + "-"*40)
        print(f"✓ Final Calculated Value = {result}")
        print("-"*40)
        
        continue_calculation = input("\nDo you want to perform another calculation? (yes/no): ").lower()
        
        if continue_calculation == 'yes':
            continue
        elif continue_calculation == 'no':
            print("\nThank you for using the calculator!")
            print("="*40 + "\n")
            break
        else:
            print("❌ Invalid input. Please enter 'yes' or 'no'.\n")


# ===========================
# RUN PROGRAM
# ===========================

if __name__ == "__main__":
    main()