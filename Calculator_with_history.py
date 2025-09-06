HISTORY_FILE = "history.txt"

def show_history():
    file = open(HISTORY_FILE, "r")
    lines = file.readlines()
    if len(lines) == 0:
        print("No history found!")
    else:
        print("\nCalculation History:")
        for line in lines:
            print(line.strip())
    file.close()

def clear_history():
    file = open(HISTORY_FILE, "w")
    file.close()
    print("History cleared!")

def save_to_history(expression, result):
    file = open(HISTORY_FILE, "a")
    file.write(expression + " = " + str(result) + "\n")
    file.close()

def calculate(user_input):
    parts = user_input.split()
    if len(parts) != 3:
        print("Invalid input. Please enter in the format: number operator number (e.g., 5 + 3)")
        return 

    num1 = float(parts[0])
    op = parts[1]
    num2 = float(parts[2])

    if op == '+':
        result = num1 + num2
    elif op == '-':
        result = num1 - num2
    elif op == '*':
        result = num1 * num2
    elif op == '/':
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            return
        result = num1 / num2
    else:
        print("Invalid operator. Please use +, -, *, or /.")
        return
    
    if int(result) == result:
        result = int(result)  # Convert result to integer
    print("Result:", result)
    save_to_history(user_input, result)

def main():
    while True:
        print("----SIMPLE CALCULATOR----")
        print("1. Calculate")
        print("2. Show History")
        print("3. Clear History")
        print("4. Exit")
        
        choice = input("Choose an option (1-4): ").strip()
        
        if choice == '1':
            user_input = input("Enter calculation (e.g., 5 + 3): ").strip()
            calculate(user_input)
        elif choice == '2':
            show_history()
        elif choice == '3':
            clear_history()
        elif choice == '4':
            print("Exiting the calculator. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

main()
# Calling the main function to start the calculator
# This code implements a simple calculator with history functionality.