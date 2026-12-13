"""Split a restaurant bill, including tip, among people."""
bill = float(input("Bill: "))
tip_percent = float(input("Tip %: "))
people = int(input("People: "))
tip = bill * tip_percent / 100
total = bill + tip
per_person = total / people
premium_table = per_person > 500 and people >= 4
print(f"Tip: {tip:.2f}")
print(f"Total: {total:.2f}")
print(f"Per person: {per_person:.2f}")
print("Premium table:", premium_table)
