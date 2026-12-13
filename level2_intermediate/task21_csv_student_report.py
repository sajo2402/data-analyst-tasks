"""Create a student CSV, calculate averages, and write a result report."""
import csv

source = "students.csv"
with open(source, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "python", "sql", "excel"])
    writer.writerows([
        ["Asha",82,75,90], ["Ravi",45,52,38], ["Meena",91,88,95],
        ["Kiran",67,59,72], ["Divya",38,41,45]
    ])

rows = []
with open(source, "r", newline="", encoding="utf-8") as file:
    for record in csv.DictReader(file):
        python = int(record["python"])
        sql = int(record["sql"])
        excel = int(record["excel"])
        average = (python + sql + excel) / 3
        rows.append({"name": record["name"], "total": python + sql + excel,
                     "average": round(average, 2), "result": "Pass" if average >= 50 else "Fail"})

with open("results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "total", "average", "result"])
    writer.writeheader()
    writer.writerows(rows)
for row in rows:
    print(row["name"], f'{row["average"]:.2f}'.rstrip('0').rstrip('.') if '.' in f'{row["average"]:.2f}' else f'{row["average"]:.2f}', row["result"])
topper = max(rows, key=lambda row: row["average"])
print("Topper:", topper["name"])
