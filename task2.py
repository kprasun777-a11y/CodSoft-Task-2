# TASK - 2
def calculator():
    while True:
        print("\n--- Simple Calculator ---")
        
        try:
            num1 = eval(input("Enter first number: "))
            num2 = eval(input("Enter second number: "))
        except ValueError:
            print(" Please enter valid numbers!")
            continue

        print("\nSelect operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")

        choice = input("Enter choice (1/2/3/4): ")

        if choice == '1':
            print("Result:", num1 + num2)
        elif choice == '2':
            print("Result:", num1 - num2)
        elif choice == '3':
            print("Result:", num1 * num2)
        elif choice == '4':
            if num2 != 0:
                print("Result:", num1 / num2)
            else:
                print(" Error: Division by zero is not allowed.")
        else:
            print(" Invalid choice. Please enter 1, 2, 3, or 4.")

        again = input("\nDo you want to calculate again? (y/n): ").lower()
        if again != 'y':
            print(" Goodbye!")
            break
calculator()
