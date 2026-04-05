import numpy as np

X = np.array([1,2,3])
Y = np.array([2,2.8,3.6])

# Calculate coefficients
m = (len(X)*np.sum(X*Y) - np.sum(X)*np.sum(Y)) / (len(X)*np.sum(X**2) - (np.sum(X))**2)
c = (np.sum(Y) - m*np.sum(X)) / len(X)

print("Equation: y =", m, "x +", c)

# Prediction
x_input = 4
y_pred = m * x_input + c

print("Predicted y:", y_pred)
