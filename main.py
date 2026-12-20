
print("====================================")
print("       STUDENT GRADE ANALYZER")
print("====================================")

#Student Information

student_name = input("Enter Student Name: ")
roll_number = input("Enter Roll Number: ")

print("\nStudent Name:", student_name)
print("Roll Number:", roll_number)

# Subject Marks Input

print("\nEnter Marks of 5 Subjects")

subjects = ["Python", "DBMS", "Mathematics", "Computer Networks", "Operating System"]

marks = []

for subject in subjects:

    while True:
        try:
            mark = int(input(f"Enter marks for {subject}: "))

            if 0 <= mark <= 100:
                marks.append(mark)
                break

            else:
                print("Invalid marks! Enter marks between 0 and 100.")

        except ValueError:
            print("Please enter numbers only!")

print("\nSubject Marks:", marks)

# Total and Average Calculation

total_marks = sum(marks)

average_marks = total_marks / len(marks)

percentage = (total_marks / 500) * 100

print("\n========== MARKS SUMMARY ==========")

print("Total Marks:", total_marks, "/ 500")
print("Average Marks:", f"{average_marks:.2f}")
print("Percentage:", f"{percentage:.2f}%")

# Grade and Pass/Fail Calculation

if any(mark < 33 for mark in marks):
    result = "FAIL"
    grade = "F"

elif percentage >= 90:
    grade = "A+"
    result = "PASS"

elif percentage >= 80:
    grade = "A"
    result = "PASS"

elif percentage >= 70:
    grade = "B"
    result = "PASS"

elif percentage >= 60:
    grade = "C"
    result = "PASS"

elif percentage >= 45:
    grade = "D"
    result = "PASS"

else:
    grade = "E"
    result = "PASS"

print("\n========== FINAL RESULT ==========")
print("Grade:", grade)
print("Result:", result)

# Student Performance Report

student_report = {
    "Name": student_name,
    "Roll Number": roll_number,
    "Subject Marks": dict(zip(subjects, marks)),
    "Total Marks": total_marks,
    "Average": average_marks,
    "Percentage": percentage,
    "Grade": grade,
    "Result": result
}


# Function to Display Report

def display_report(report):

    print("\n========== STUDENT REPORT ==========")

    print("Name:", report["Name"])
    print("Roll Number:", report["Roll Number"])

    print("\nSubject-wise Marks:")

    for subject, mark in report["Subject Marks"].items():
        print(subject, ":", mark)

    print("\nTotal Marks:", report["Total Marks"], "/ 500")
    print("Average:", f"{report['Average']:.2f}")
    print("Percentage:", f"{report['Percentage']:.2f}%")
    print("Grade:", report["Grade"])
    print("Final Result:", report["Result"])

    print("====================================")


# Calling Function

display_report(student_report)