"""Find primes from 1 to 100 and play a five-attempt guessing game."""
# A divisor only needs to be checked up to the square root.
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
    text = input().strip()
    if not text.isdigit():
        print(f"Guess: {text} -> Enter digits only")
        continue
    attempt_count += 1
    guess = int(text)
    if guess == secret:
        print(f"Guess: {text} -> Correct! You took {attempt_count} attempts.")
        break
    if guess > secret:
        print(f"Guess: {text} -> Too high")
    else:
        print(f"Guess: {text} -> Too low")
if attempt_count == 5 and guess != secret:
    print("The number was", secret)
