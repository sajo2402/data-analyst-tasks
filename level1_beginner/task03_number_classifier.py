"""Classify an integer as positive/negative/zero and for divisibility and parity."""
# The sign, parity, and divisibility checks are independent.
number = int(input())
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")
print("Even" if number % 2 == 0 else "Odd")
print("Divisible by 3" if number % 3 == 0 else "Not divisible by 3")
print("Divisible by 5" if number % 5 == 0 else "Not divisible by 5")
