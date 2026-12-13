"""Explore Python conversion traps and evaluate expressions safely."""
EXPRS = ['int("5") + 2', '"5" + "2"', 'int(3.9)', 'round(2.5)', 'bool("")', 'bool("0")', 'str(10) + "1"', 'float("3") / 2', 'int("3.5")', '"3" * 3']
# Predictions: 7, '52', 3, 2, False, True, '101', 1.5, ValueError, '333'
for expression in EXPRS:
    try:
        print(expression, "->", eval(expression))
    except Exception as error:
        print(expression, "->", type(error).__name__)

# bool('0') is True because a non-empty string is truthy; bool('') is False because it has no characters.
print("Correct 3.5 conversion:", int(float("3.5")))
first = input("Enter first number: ")
second = input("Enter second number: ")
print("Sum:", float(first) + float(second))
