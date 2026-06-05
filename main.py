name = input("Enter student name:")
roll_no = input("Enter roll number:")
mark1 = float(input("Enter marks for subject 1:"))
mark2 = float(input("Enter marks for subject 2:"))
student = {
    "Name":name,
    "Roll No":roll_no,
    "Subject 1": mark1,
    "Subject 2": mark2
}
total = mark1 + mark2
percentage = (total / 200) * 100 # Assuming max marks for each subject is 100
passed =  mark1 >= 40 and mark2 >= 40 # Changed 'marks' to 'mark2'
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
else:
    grade = "F"

status = "PASS" if passed else "FAIL"
remark = "Excellent!" if grade == "A+" else "Good." if grade in ("A", "B") else "Needs improvement." if grade == "C" else "Fail."

print("\nSTUDENT REPORT CARD") 
print(f"\nName: {student['Name']}")
print(f"Roll No: {student['Roll No']}")
print(f"\nSubject 1: {student['Subject 1']}")
print(f"Subject 2: {student['Subject 2']}")
print(f"\nTotal Marks: {total}") 
print(f"Percentage: {percentage:.2f}%") 
print(f"Grade: {grade}")
print(f"\nRemark: {remark}")
print(f"Status: {status}")
