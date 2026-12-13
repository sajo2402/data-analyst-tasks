"""Choose for or while loops and practice equivalent loop styles."""
print("1. print 1 to 10: for - known range")
print("2. ask password until correct: while - condition is unknown in advance")
print("3. sum digits of a number: while - number is changed until zero")
print("4. visit every item in a list: for - one pass over known items")
print("5. exactly 3 login attempts: for - fixed number of attempts")
print("6. halve a number until below 1: while - stopping depends on changing value")

print("Numbers:")
for number in range(1, 11):
    print(number)

password = input("Password: ")
while password != "admin123":
    password = input("Password: ")
print("Welcome!")

number = 4829
remaining = number
sum_digits = 0
while remaining:
    sum_digits += remaining % 10
    remaining //= 10
print("Sum of digits:", sum_digits)

for attempt in range(1, 4):
    entered = input("Login attempt: ")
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
