"""Use math, statistics, and datetime modules."""
import math
import statistics
from datetime import date, datetime

print("sqrt:", math.sqrt(144))
print("ceil:", math.ceil(4.2))
print("floor:", math.floor(4.8))
print("factorial:", math.factorial(6))
print("circle area:", math.pi * 7 ** 2)
values = [12,15,12,18,20,15,12]
print("mean:", round(statistics.mean(values), 3))
print("median:", statistics.median(values))
print("mode:", statistics.mode(values))
today = date.today()
print("Today:", today.strftime("%d-%m-%Y"))
target = date(2026, 12, 31)
print("Days remaining:", (target - today).days)
