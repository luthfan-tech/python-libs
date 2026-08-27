import numpy as np


# ============================================================
# NumPy Mini Task — Student Marks Analysis
# ============================================================


# Student marks
# Columns represent:
# 0 = Subject 1
# 1 = Subject 2
# 2 = Subject 3

students = np.array([
    "Student 1",
    "Student 2",
    "Student 3",
    "Student 4",
    "Student 5"
])

marks = np.array([
    [85, 78, 92],
    [72, 88, 79],
    [95, 91, 89],
    [64, 70, 75],
    [88, 84, 90]
])


# 1. Calculate each student's total

student_totals = marks.sum(axis=1)


# 2. Calculate each student's average

student_averages = marks.mean(axis=1)


# 3. Find the highest-scoring student

best_student_idx = np.argmax(student_totals)
best_student = students[best_student_idx]
best_total = student_totals[best_student_idx]


# 4. Calculate subject-wise averages

subject_averages = marks.mean(axis=0)


# 5. Find all marks above 80

high_marks = marks[marks > 80]


# 6. Bonus — highest mark in each subject

subject_maxes = marks.max(axis=0)


# Display results

print("=" * 55)
print("STUDENT MARKS ANALYSIS")
print("=" * 55)

print("\nMarks:")
print(marks)

print("\n1. Student Totals:")
for student, total in zip(students, student_totals):
    print(f"{student}: {total}")


print("\n2. Student Averages:")
for student, average in zip(students, student_averages):
    print(f"{student}: {average:.2f}")


print("\n3. Highest Scorer:")
print(f"{best_student} with a total of {best_total}")


print("\n4. Subject Averages:")
for i, average in enumerate(subject_averages, start=1):
    print(f"Subject {i}: {average:.2f}")


print("\n5. Marks Above 80:")
print(high_marks)


print("\n6. Highest Mark in Each Subject:")
for i, maximum in enumerate(subject_maxes, start=1):
    print(f"Subject {i}: {maximum}")

print("\n" + "=" * 55)