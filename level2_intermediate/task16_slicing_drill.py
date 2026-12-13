"""Practice string and list slicing with ten examples."""
# Slices use an exclusive end index and may include a step.
text = 'DataAnalystTraining2026'
nums = list(range(10, 110, 10))
print("(a)", text[:4])
print("(b)", text[-4:])
print("(c)", text[4:11])
print("(d)", text[::-1])
print("(e)", text[::3])
print("(f)", nums[:3])
print("(g)", nums[-3:])
print("(h)", nums[1::2])
print("(i)", nums[::-1])
print("(j)", nums[3:7])
