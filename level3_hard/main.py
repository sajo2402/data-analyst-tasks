"""Menu-driven program that uses functions from my_utils.py."""
import my_utils

while True:
    print("1. Prime check")
    print("2. Factorial")
    print("3. Fibonacci")
    print("4. Temp convert")
    print("5. Stats")
    print("6. Exit")
    choice = input("Choose: ")
    if choice == "1":
        n = int(input("Number: "))
        print("Prime:", my_utils.is_prime(n))
    elif choice == "2":
        n = int(input("Number: "))
        print("Factorial:", my_utils.factorial(n))
    elif choice == "3":
        n = int(input("Terms: "))
        print("Fibonacci:", my_utils.fibonacci(n))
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
