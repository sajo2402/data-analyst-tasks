"""Demonstrate *args, **kwargs, and the mutable default argument trap."""
def total(*nums):
    return sum(nums)

def average(*nums):
    return sum(nums) / len(nums) if nums else 0

def build_profile(name, **info):
    print(name, info)

print("Total:", total(4, 6, 10))
print("Average:", round(average(4, 6, 10), 2))
build_profile("Asha", age=20, city="Pune")

# Buggy: [] is created once and reused every time the function is called.
def buggy_add_item(item, basket=[]):
    basket.append(item)
    return basket
print("Buggy:", buggy_add_item("pen"), buggy_add_item("book"))

# Fixed: basket is created inside the call when it is needed.
def fixed_add_item(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket
print("Fixed:", fixed_add_item("pen"))
print("Fixed:", fixed_add_item("book"))
