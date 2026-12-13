"""Menu-driven program that uses functions from my_utils.py."""
import my_utils

# Keep returning to the menu until the user selects Exit.
while True:
    print("1. Prime check 2. Factorial 3. Fibonacci")
    print("4. Temp convert 5. Stats 6. Exit")
    choice = input()
    if choice == "1":
        n = int(input("Number: "))
        print("Prime:", my_utils.is_prime(n))
    elif choice == "2":
        n = int(input("Number: "))
        print("Factorial:", my_utils.factorial(n))
    elif choice == "3":
        n = int(input())
        print(f"Choice: 3 | Terms: {n} -> {my_utils.fibonacci(n)}")
    elif choice == "4":
        c = float(input("Celsius: "))
        print("Fahrenheit:", my_utils.celsius_to_fahrenheit(c))
    elif choice == "5":
        values = [float(value) for value in input("Numbers separated by spaces: ").split()]
        print("Stats:", my_utils.stats_summary(values))
    elif choice == "6":
        print("Goodbye")
        break
    else:
        print("Invalid choice")
