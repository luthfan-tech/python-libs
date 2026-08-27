import numpy as np


# ============================================================
# NumPy Practice — Day 1
# ============================================================


# Exercise 1 — Array creation
# Create a NumPy array containing 10, 20, 30, 40, 50.

a = np.array([10, 20, 30, 40, 50])

print("Exercise 1:")
print(a)


# Exercise 2 — arange
# Create an array containing the even numbers from 0 through 18.

a = np.arange(0, 20, 2)

print("\nExercise 2:")
print(a)


# Exercise 3 — linspace
# Create 6 evenly spaced values between 0 and 1.

a = np.linspace(0, 1, 6)

print("\nExercise 3:")
print(a)


# Exercise 4 — zeros / ones
# Create:
# - a 3 × 4 array of zeros
# - a 2 × 5 array of ones

zeros_array = np.zeros((3, 4))
ones_array = np.ones((2, 5))

print("\nExercise 4:")
print("Zeros:")
print(zeros_array)

print("Ones:")
print(ones_array)


# Exercise 5 — Array properties
# Check shape, ndim, size, and dtype.

a = np.arange(24).reshape(4, 6)

print("\nExercise 5:")
print("Array:")
print(a)
print("Shape:", a.shape)
print("Dimensions:", a.ndim)
print("Size:", a.size)
print("Data type:", a.dtype)


# Exercise 6 — Indexing
# Using a 3 × 4 array:
# - first element
# - last element
# - element in row 2, column 3

a = np.arange(1, 13).reshape(3, 4)

print("\nExercise 6:")
print("Array:")
print(a)
print("First element:", a[0, 0])
print("Last element:", a[-1, -1])
print("Row 2, Column 3:", a[1, 2])


# Exercise 7 — Slicing
# Extract:
# - first two rows
# - last two columns
# - second row

print("\nExercise 7:")

print("First two rows:")
print(a[:2, :])

print("Last two columns:")
print(a[:, -2:])

print("Second row:")
print(a[1, :])


# Exercise 8 — Reshape
# Create numbers 1–20 and reshape them into a 4 × 5 matrix.

matrix = np.arange(1, 21).reshape(4, 5)

print("\nExercise 8:")
print(matrix)


# Exercise 9 — Flatten
# Flatten the matrix from Exercise 8.

flat_array = matrix.flatten()

print("\nExercise 9:")
print(flat_array)


# Exercise 10 — Arithmetic
# Given prices:
# - calculate prices after a 10% increase
# - calculate prices after a 10% decrease
# - calculate squared prices

prices = np.array([100, 200, 300, 400])

increased_prices = prices * 1.10
decreased_prices = prices * 0.90
squared_prices = prices ** 2

print("\nExercise 10:")
print("Original prices:", prices)
print("After 10% increase:", increased_prices)
print("After 10% decrease:", decreased_prices)
print("Squared prices:", squared_prices)


# Exercise 11 — Aggregation
# Calculate:
# - total
# - mean
# - minimum
# - maximum
# - standard deviation

scores = np.array([72, 85, 91, 64, 88, 95, 76])

print("\nExercise 11:")
print("Total:", scores.sum())
print("Mean:", scores.mean())
print("Minimum:", scores.min())
print("Maximum:", scores.max())
print("Standard deviation:", scores.std())


# Exercise 12 — Row statistics
# Calculate each student's total and average.

scores = np.array([
    [80, 90, 70],
    [65, 75, 85],
    [95, 88, 92],
    [60, 70, 68]
])

student_totals = scores.sum(axis=1)
student_averages = scores.mean(axis=1)

print("\nExercise 12:")
print("Student totals:", student_totals)
print("Student averages:", np.round(student_averages, 2))


# Exercise 13 — Column statistics
# Calculate the average for each subject.

subject_averages = scores.mean(axis=0)

print("\nExercise 13:")
print("Subject averages:", np.round(subject_averages, 2))


# Exercise 14 — Boolean filtering
# Find:
# - marks greater than 80
# - marks between 70 and 90

above_80 = scores[scores > 80]

between_70_90 = scores[
    (scores >= 70) & (scores <= 90)
]

print("\nExercise 14:")
print("Marks greater than 80:", above_80)
print("Marks between 70 and 90:", between_70_90)


# Exercise 15 — Broadcasting
# Add [5, 0, 10] to every student's scores.

adding_scores = scores + np.array([5, 0, 10])

print("\nExercise 15:")
print("Original scores:")
print(scores)

print("After broadcasting:")
print(adding_scores)