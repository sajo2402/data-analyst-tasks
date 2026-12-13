"""Convert marks and attendance into a grade and eligibility result."""
# Low attendance takes precedence over assigning a grade.
marks = int(input())
attendance = float(input())
if marks < 0 or marks > 100:
    print(f"Marks: {marks} Attendance: {attendance:g} -> Invalid marks")
else:
    if attendance < 75:
        print(f"Marks: {marks} Attendance: {attendance:g} -> Detained (low attendance)")
    else:
        if marks >= 90:
            grade = "O"
        elif marks >= 80:
            grade = "A"
        elif marks >= 70:
            grade = "B"
        elif marks >= 60:
            grade = "C"
        elif marks >= 50:
            grade = "D"
        else:
            grade = "F"
        print(f"Marks: {marks} Attendance: {attendance:g} -> Grade {grade}, Eligible")
