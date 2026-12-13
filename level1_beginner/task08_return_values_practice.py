"""Practice functions that return values and tuples."""
def is_even(n):
    return n % 2 == 0

def square(n):
    return n * n

def cube(n):
    return n * n * n

def max_of_three(a, b, c):
    largest = a
    if b > largest:
        largest = b
    if c > largest:
        largest = c
    return largest

def min_max(lst):
    smallest = lst[0]
    largest = lst[0]
    for value in lst:
        if value < smallest:
            smallest = value
        if value > largest:
            largest = value
    return smallest, largest

print(is_even(10))
print(square(7))
print(cube(3))
print(max_of_three(4, 19, 8))
smallest, largest = min_max([5, 2, 9])
print((smallest, largest))
