"""Print a multiplication table and use a while loop to sum 1 through N."""
# The table always has ten rows; the sum stops at the requested N.
n = int(input())
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
total = 0
counter = 1
while counter <= n:
    total += counter
    counter += 1
print(f"Sum of 1 to {n} = {total}")
