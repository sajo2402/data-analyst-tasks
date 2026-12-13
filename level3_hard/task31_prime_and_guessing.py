"""Find primes from 1 to 100 and play a five-attempt guessing game."""
primes = []
for number in range(2, 101):
    is_prime = True
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(number)
print("Primes:", primes)
print("Count:", len(primes))

secret = 37
attempt_count = 0
while attempt_count < 5:
    text = input("Guess: ").strip()
    if not text.isdigit():
        print("Enter digits only")
        continue
    attempt_count += 1
    guess = int(text)
    if guess == secret:
        print(f"Correct! You took {attempt_count} attempts.")
        break
    if guess > secret:
        print("Too high")
    else:
        print("Too low")
if attempt_count == 5 and guess != secret:
    print("The number was", secret)
