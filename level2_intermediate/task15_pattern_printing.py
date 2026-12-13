"""Print several patterns using nested loops."""
# N controls the height of all four patterns.
n = 4
print("Right-angle triangle")
for i in range(1, n + 1):
    print("*" * i)
print("Inverted triangle")
for i in range(n, 0, -1):
    print("*" * i)
print("Centred pyramid")
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))
print("Number triangle")
for i in range(1, n + 1):
    print("".join(str(j) for j in range(1, i + 1)))
