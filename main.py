import numpy as np

# Creating arrays
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([6, 7, 8, 9, 10])
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

print("Array 1:", arr1)
print("Array 2:", arr2)
print("Matrix:\n", matrix)

# Element-wise operations
addition = arr1 + arr2
subtraction = arr1 - arr2
multiplication = arr1 * arr2
division = arr2 / arr1
power = arr1 ** 2

print("Addition:", addition)
print("Multiplication:", multiplication)
print("Squared:", power)

# Matrix operations
matrix_sum = matrix + 10
matrix_product = matrix * 2
matrix_dot = np.dot(matrix, matrix.T)  # Matrix multiplication

print("Matrix + 10:\n", matrix_sum)
print("Matrix dot product:\n", matrix_dot)

# Reshaping
reshaped = matrix.reshape(1, 9)
flattened = matrix.flatten()

print("Reshaped:", reshaped)
print("Flattened:", flattened)

# Stacking arrays
vertical_stack = np.vstack((arr1, arr2))
horizontal_stack = np.hstack((arr1, arr2))

print("Vertical stack:\n", vertical_stack)
print("Horizontal stack:", horizontal_stack)

# Splitting arrays
split_arr = np.split(arr1, 5)
print("Split array:", split_arr)

# Basic statistics
mean_val = np.mean(arr1)
median_val = np.median(arr1)
std_dev = np.std(arr1)
variance = np.var(arr1)
sum_val = np.sum(matrix)
min_val = np.min(arr1)
max_val = np.max(arr1)

print(f"Mean: {mean_val}")
print(f"Standard Deviation: {std_dev}")
print(f"Matrix Sum: {sum_val}")
print(f"Min: {min_val}, Max: {max_val}")

# Axis-wise operations
row_sums = np.sum(matrix, axis=1)
column_sums = np.sum(matrix, axis=0)

print("Row sums:", row_sums)
print("Column sums:", column_sums)

# Filtering and conditional operations
filtered = arr1[arr1 > 2]
conditional = np.where(arr1 > 3, arr1 * 2, arr1)

print("Elements > 2:", filtered)
print("Conditional operation:", conditional)

# Sorting
sorted_arr = np.sort(arr2)[::-1]  # Descending order
sorted_matrix = np.sort(matrix, axis=0)

print("Sorted descending:", sorted_arr)
print("Sorted matrix by columns:\n", sorted_matrix)

# Unique elements
unique_vals = np.unique(matrix)
print("Unique values:", unique_vals)

# Matrix operations
determinant = np.linalg.det(matrix)
inverse = np.linalg.inv(matrix + np.eye(3))  # Adding identity to make invertible
eigenvalues, eigenvectors = np.linalg.eig(matrix)

print(f"Determinant: {determinant}")
print("Inverse matrix:\n", inverse)
print("Eigenvalues:", eigenvalues)

# Simulating student grades
np.random.seed(42)
grades = np.random.randint(60, 100, (5, 4))  # 5 students, 4 subjects
subjects = ['Math', 'Science', 'English', 'History']

print("Student Grades:\n", grades)
print("Subjects:", subjects)

# Analysis
average_per_student = np.mean(grades, axis=1)
average_per_subject = np.mean(grades, axis=0)
highest_per_subject = np.max(grades, axis=0)
passing_grades = grades[grades >= 70]

print("\n--- Analysis ---")
print("Average per student:", average_per_student)
print("Average per subject:", average_per_subject)
print("Highest per subject:", highest_per_subject)
print(f"Passing grades (>70): {len(passing_grades)} out of {grades.size}")

def numpy_operations_exercise():
    """Complete NumPy operations exercise for students"""
    
    # Create sample data
    data = np.random.randint(1, 50, (4, 6))
    print("Original data:\n", data)
    
    # Exercise tasks:
    # 1. Normalize the data (scale between 0-1)
    normalized = (data - np.min(data)) / (np.max(data) - np.min(data))
    
    # 2. Find elements greater than 25
    greater_than_25 = data[data > 25]
    
    # 3. Calculate row and column means
    row_means = np.mean(data, axis=1)
    col_means = np.mean(data, axis=0)
    
    # 4. Sort each row
    sorted_rows = np.sort(data, axis=1)
    
    # 5. Replace values below 10 with -1
    modified = np.where(data < 10, -1, data)
    
    print("\nResults:")
    print("Normalized data:\n", normalized)
    print("Elements > 25:", greater_than_25)
    print("Row means:", row_means)
    print("Sorted rows:\n", sorted_rows)
    print("Modified data:\n", modified)

# Run the exercise
numpy_operations_exercise()