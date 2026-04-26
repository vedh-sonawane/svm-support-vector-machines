import numpy as np
import matplotlib.pyplot as plt
from sklearn import svm

# Simple dataset (2 classes)
X = np.array([
    [1,2], [2,3], [3,3],
    [6,5], [7,7], [8,6]
])
y = np.array([0,0,0, 1,1,1])

# Train SVM
model = svm.SVC(kernel='linear', C=1.0)
model.fit(X, y)

# Plot data points
for i in range(len(X)):
    if y[i] == 0:
        plt.scatter(X[i][0], X[i][1])
    else:
        plt.scatter(X[i][0], X[i][1])

# Get hyperplane
w = model.coef_[0]
b = model.intercept_[0]

# Create line
x_vals = np.linspace(0, 10, 100)
y_vals = -(w[0] * x_vals + b) / w[1]

# Plot decision boundary
plt.plot(x_vals, y_vals)

# Plot margins
margin = 1 / np.linalg.norm(w)
y_vals_up = y_vals + margin
y_vals_down = y_vals - margin

plt.plot(x_vals, y_vals_up, linestyle='dashed')
plt.plot(x_vals, y_vals_down, linestyle='dashed')

plt.title("SVM Decision Boundary with Margin")
plt.show()