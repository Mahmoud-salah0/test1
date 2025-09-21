def calculator():
    print("Simple Calculator")
    print("Operations: +, -, *, /")
    print("Type 'quit' to exit")
    
    while True:
        try:
            # Get user input
            expression = input("\nEnter expression (e.g., 5 + 3): ").strip()
            
            # Check if user wants to quit
            if expression.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            # Validate input format
            if not any(op in expression for op in ['+', '-', '*', '/']):
                print("Error: Please include an operator (+, -, *, /)")
                continue
            
            # Split the expression
            for op in ['+', '-', '*', '/']:
                if op in expression:
                    parts = expression.split(op, 1)
                    if len(parts) == 2:
                        try:
                            num1 = float(parts[0].strip())
                            num2 = float(parts[1].strip())
                            
                            # Perform calculation
                            if op == '+':
                                result = num1 + num2
                            elif op == '-':
                                result = num1 - num2
                            elif op == '*':
                                result = num1 * num2
                            elif op == '/':
                                if num2 == 0:
                                    print("Error: Division by zero!")
                                    continue
                                result = num1 / num2
                            
                            print(f"Result: {result}")
                            break
                        except ValueError:
                            print("Error: Please enter valid numbers")
                            break
                    else:
                        print("Error: Invalid expression format")
                        break
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")

# Run the calculator
if __name__ == "__main__":
    calculator()