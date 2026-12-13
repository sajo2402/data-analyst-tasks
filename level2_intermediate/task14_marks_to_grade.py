"""Convert marks and attendance into a grade and eligibility result."""
marks = int(input("Marks: "))
attendance = float(input("Attendance %: "))
if marks < 0 or marks > 100:
    print("Invalid marks")
else:
    if attendance < 75:
        grade = "F" if marks < 50 else ("O" if marks >= 90 else "A" if marks >= 80 else "B" if marks >= 70 else "C" if marks >= 60 else "D")
        print("Grade", grade)
        print("Detained (low attendance)")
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
        print("Grade", grade)
        print("Eligible")
