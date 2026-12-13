"""Split a restaurant bill, including tip, among people."""
# Read all inputs before calculating tip and the per-person amount.
bill = float(input())
tip_percent = float(input())
people = int(input())
tip = bill * tip_percent / 100
total = bill + tip
per_person = total / people
premium_table = per_person > 500 and people >= 4
print(f"Bill: {bill:g} Tip %: {tip_percent:g} People: {people}")
print(f"Tip : {tip:.2f}")
print(f"Total : {total:.2f}")
print(f"Per person : {per_person:.2f}")
print("Premium table:", premium_table)
