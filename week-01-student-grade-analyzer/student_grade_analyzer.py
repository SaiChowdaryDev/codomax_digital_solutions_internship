# Week 1 — Student Grade Analyzer Using Python
# Stores student names and marks in a dictionary, calculates total and average,
# assigns grades with if-elif-else, and prints a formatted report.


def get_grade_and_status(average):
    """Return letter grade and Pass/Fail status based on average marks."""
    if average >= 90:
        return "A+", "Pass"
    elif average >= 80:
        return "A", "Pass"
    elif average >= 70:
        return "B", "Pass"
    elif average >= 60:
        return "C", "Pass"
    elif average >= 50:
        return "D", "Pass"
    else:
        return "F", "Fail"


def main():
    # Step 1: Store student names and subject marks in a dictionary
    students = {
        "Aarav Sharma": {"Math": 88, "Science": 92, "English": 85, "History": 79},
        "swathi": {"Math": 95, "Science": 91, "English": 94, "History": 90},
        "Rohan Verma": {"Math": 62, "Science": 58, "English": 67, "History": 61},
        "Sneha Reddy": {"Math": 41, "Science": 38, "English": 48, "History": 45},
        "Kiran Patel": {"Math": 74, "Science": 79, "English": 72, "History": 76},
    }

    print("=" * 68)
    print(f"{'STUDENT GRADE REPORT':^68}")
    print("=" * 68)
    print(f"{'Name':<18}{'Total':>8}{'Max':>6}{'Average':>10}{'Grade':>8}{'Status':>10}")
    print("-" * 68)

    class_total_avg = 0
    top_student = ""
    top_average = -1

    # Step 2: Calculate total, average, grade, and status for each student
    for name, marks in students.items():
        total = sum(marks.values())
        max_marks = len(marks) * 100
        average = total / len(marks)
        grade, status = get_grade_and_status(average)

        class_total_avg += average
        if average > top_average:
            top_average = average
            top_student = name

        # Step 3: Print row for each student
        print(
            f"{name:<18}{total:>8}{max_marks:>6}{average:>9.2f}%{grade:>8}{status:>10}"
        )

    # Step 4: Print simple class summary
    class_average = class_total_avg / len(students)
    print("-" * 68)
    print(f"Class Average : {class_average:.2f}%")
    print(f"Top Scorer    : {top_student} ({top_average:.2f}%)")
    print("=" * 68)


if __name__ == "__main__":
    main()
