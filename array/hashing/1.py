# Linear model example: y = w1*x1 + w2*x2
import numpy as np

# Dataset
X = np.array([[4, 2],
              [1, 2],
              [0, 5],
              [2, 1]], dtype=float)

y = np.array([8, 5, 10, 4], dtype=float)

# Initialize weights
w = np.array([0.0, 0.0])
learning_rate = 0.01 # Determines the size of each weight update, no need to focus on this detail now
steps = 1000
n = X.shape[0]  # number of data points

# Training loop
for step in range(steps):
    # Compute predictions
    y_pred = np.dot(X, w)

    # Compute error
    error = y - y_pred

    # Update weights using gradient descent
    gradient = -(2/n) * np.dot(X.T, error) # Computes the direction to adjust weights; no need to dive into the math now
    w = w - learning_rate * gradient

    # Optional: print every 10 steps
    if (step+1) % 10 == 0:
        print(f"After Step {step+1}: w1 = {w[0]:.6f}, w2 = {w[1]:.6f}")

# Final weights
print("\nFinal learned weights:")
print(f"w1 = {w[0]:.6f}, w2 = {w[1]:.6f}")

# Predict for a new input
x_new = np.array([3, 4])
y_new = np.dot(x_new, w)
print(f"\nPrediction for x1=3, x2=4: y = {y_new:.2f}")
