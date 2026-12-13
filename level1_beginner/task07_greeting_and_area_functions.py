"""Return greeting and area values through reusable functions."""
# Area functions return values so callers choose how to display them.
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

def area_rect(length, breadth):
    return length * breadth

def area_circle(radius):
    return 3.14159 * radius * radius

print(greet("Asha"))
print(greet("Ravi", greeting="Good morning"))
print("Area of rectangle:", area_rect(10, 5))
print("Area of circle:", area_circle(5))
