"""Reusable utility functions for prime checks, sequences, and statistics."""
import statistics

# Each helper is independent so it can also be tested directly.
def is_prime(n):
    """Return True if n is prime; otherwise return False."""
    if n < 2:
        return False
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False
    return True

def factorial(n):
    """Return n! recursively."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    """Return a list containing the first n Fibonacci numbers."""
    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result

def celsius_to_fahrenheit(c):
    """Convert a Celsius temperature to Fahrenheit."""
    return c * 9 / 5 + 32

def stats_summary(lst):
    """Return minimum, maximum, and mean for a non-empty list."""
    if not lst:
        raise ValueError("list cannot be empty")
    return min(lst), max(lst), statistics.mean(lst)
