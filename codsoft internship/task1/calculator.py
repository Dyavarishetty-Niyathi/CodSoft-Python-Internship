history = [] # create an empty list named history to store our past calculation

while True:
    print("\n  MY TASK1- Simple Calculator")
    a = float(input("Enter your first number: "))
    b = float(input("Enter your second number: "))
    operator = input("Enter any operation (+, -, *, /,**): ")

    if operator == '+':
        result = a + b
    elif operator == '-':
        result = a - b
    elif operator == '*':
        result = a * b
    elif operator == '**':
        result = a ** b
    elif operator == '/':
        if b != 0:
            result = a / b
        else:
            print("Cannot divide by zero")
            continue
    else:
        print("Invalid operation")
        continue

    print("Result:", result)
    history.append(f"{a} {operator} {b} = {result}") # our past calculations are formatted and appended to the list we have created

    another = input("Do you want another calculation? (y/n): ") # Ask if user wants another calculation
    if another != 'y':
        break

show_history = input("\nDo you want to see your calculation history? (y/n): ") # Ask if user wants to see their history
if show_history == 'y':
    print("\n--- Calculation History ---")
    for record in history:
        print(record)
        print("\nExiting..but I'll be here to sum up our next calculation")
else:
    print("\nExiting..but I'll be here to sum up our next calculation")
