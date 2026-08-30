```python
# ============================================================
# PyTorch Mini Task — Linear Regression
# ============================================================

import torch
import torch.nn as nn
import torch.optim as optim


# ============================================================
# 1. Training Data
# ============================================================

# Underlying relationship:
# y = 4x + 1

x = torch.tensor([
    [1.0],
    [2.0],
    [3.0],
    [4.0],
    [5.0]
])

y = torch.tensor([
    [5.0],
    [9.0],
    [13.0],
    [17.0],
    [21.0]
])


# ============================================================
# 2. Create the Linear Model
# ============================================================

# One input feature → one output
model = nn.Linear(
    in_features=1,
    out_features=1
)


# ============================================================
# 3. Loss Function
# ============================================================

# Mean Squared Error measures prediction error.
criterion = nn.MSELoss()


# ============================================================
# 4. Optimizer
# ============================================================

# SGD updates the model parameters using gradients.
optimizer = optim.SGD(
    model.parameters(),
    lr=0.01
)


# ============================================================
# 5. Training Loop
# ============================================================

epochs = 1000

for epoch in range(epochs):

    # ----------------------------
    # Forward pass
    # ----------------------------

    predictions = model(x)

    # ----------------------------
    # Calculate loss
    # ----------------------------

    loss = criterion(predictions, y)

    # ----------------------------
    # Clear previous gradients
    # ----------------------------

    optimizer.zero_grad()

    # ----------------------------
    # Backpropagation
    # ----------------------------

    loss.backward()

    # ----------------------------
    # Update model parameters
    # ----------------------------

    optimizer.step()

    # Print progress every 100 epochs
    if (epoch + 1) % 100 == 0:
        print(
            f"Epoch {epoch + 1:4d} | "
            f"Loss: {loss.item():.6f}"
        )


# ============================================================
# 6. Inspect Learned Parameters
# ============================================================

weight = model.weight.item()
bias = model.bias.item()

print("\n==============================")
print("Training Complete")
print("==============================")

print(f"Learned weight: {weight:.4f}")
print(f"Learned bias:   {bias:.4f}")

print(
    f"Learned formula: "
    f"y = {weight:.4f}x + {bias:.4f}"
)


# ============================================================
# 7. Make a New Prediction
# ============================================================

new_x = torch.tensor([[6.0]])

model.eval()

with torch.no_grad():
    prediction = model(new_x)

print(f"\nPrediction for x = 6: {prediction.item():.4f}")

print("\nExpected value: approximately 25.0")
```
