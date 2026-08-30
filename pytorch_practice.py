```python
# ============================================================
# PyTorch Practice — Day 4
# ============================================================

import numpy as np
import torch


# ============================================================
# Exercise 1 — Tensor Creation
# ============================================================

# Create a scalar (0D tensor)
scalar = torch.tensor(42)

# Create a 1D tensor
vector = torch.tensor([1, 2, 3])

# Create a 2D tensor
matrix = torch.tensor([
    [1, 2],
    [3, 4]
])

# Print tensor properties
print("Scalar - Shape:", scalar.shape,
      "| ndim:", scalar.ndim,
      "| dtype:", scalar.dtype)

print("1D - Shape:", vector.shape,
      "| ndim:", vector.ndim,
      "| dtype:", vector.dtype)

print("2D - Shape:", matrix.shape,
      "| ndim:", matrix.ndim,
      "| dtype:", matrix.dtype)


# ============================================================
# Exercise 2 — Tensor Creation Functions
# ============================================================

zeros_t = torch.zeros((2, 3))
ones_t = torch.ones(4)
arange_t = torch.arange(0, 10, 2)
rand_t = torch.rand((3, 3))

print("\nZeros shape:", zeros_t.shape)
print("Ones shape:", ones_t.shape)
print("Arange shape:", arange_t.shape)
print("Random shape:", rand_t.shape)


# ============================================================
# Exercise 3 — Indexing
# ============================================================

t3x3 = torch.tensor([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

first_row = t3x3[0]
last_row = t3x3[-1]
first_col = t3x3[:, 0]
center_elem = t3x3[1, 1]
bottom_right = t3x3[2, 2]

print("\nFirst row:", first_row)
print("Last row:", last_row)
print("First column:", first_col)
print("Center element:", center_elem)
print("Bottom-right:", bottom_right)


# ============================================================
# Exercise 4 — Tensor Mathematics
# ============================================================

a = torch.tensor([1.0, 2.0, 3.0])
b = torch.tensor([4.0, 5.0, 6.0])

print("\nAddition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Power:", a ** 2)


# ============================================================
# Exercise 5 — Aggregations
# ============================================================

data = torch.tensor([
    [1.0, 2.0],
    [3.0, 4.0]
])

print("\nSum:", data.sum())
print("Mean:", data.mean())
print("Min:", data.min())
print("Max:", data.max())


# ============================================================
# Exercise 6 — NumPy ↔ PyTorch Conversion
# ============================================================

np_arr = np.array([10, 20, 30])

# NumPy → PyTorch
tensor_from_np = torch.from_numpy(np_arr)

# PyTorch → NumPy
back_to_np = tensor_from_np.numpy()

print("\nOriginal NumPy array:", np_arr)
print("Converted tensor:", tensor_from_np)
print("Converted back to NumPy:", back_to_np)


# ============================================================
# Exercise 7 — Autograd
# ============================================================

# y = x²
# dy/dx = 2x
# At x = 5:
# dy/dx = 10

x = torch.tensor(5.0, requires_grad=True)

y = x ** 2

# Calculate gradient
y.backward()

print("\nValue of x:", x)
print("Value of y:", y)
print("Calculated gradient:", x.grad)


# ============================================================
# Exercise 8 — CPU vs GPU
# ============================================================

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

print("\nAvailable device:", device)
print("CUDA available:", torch.cuda.is_available())
```
