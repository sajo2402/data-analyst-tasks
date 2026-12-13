"""Choose for or while loops and practice equivalent loop styles."""
print("Part A:")
print("1. for - the range is known")
print("2. while - repeat until the password is correct")
print("3. while - continue until the number becomes zero")
print("4. for - visit each item in the list")
print("5. for - exactly three attempts are required")
print("6. while - stop when the changing number is below one")

print("Numbers:")
for number in range(1, 11):
    print(number)

number = 4829
remaining = number
sum_digits = 0
while remaining:
    sum_digits += remaining % 10
    remaining //= 10
print(f"Sum of digits of {number} = {sum_digits}")

# This fixed-range login loop stops early when the correct password is entered.
for attempt in range(1, 4):
    entered = input()
    if entered == "admin123":
        print(f"Attempt {attempt}/3: Welcome!")
        break
    print(f"Attempt {attempt}/3: wrong password")

# for-loop rewritten as while
counter = 0
while counter < 5:
    print("while version:", counter)
    counter += 1

# while-loop rewritten as for with break
counter = 0
for _ in range(100):
    if counter >= 5:
        break
    print("for version:", counter)
    counter += 1
