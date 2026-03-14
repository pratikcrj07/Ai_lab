# Define inputs for OR gate (all 4 combinations)
inputs = [(0, 0), (0, 1), (1, 0), (1, 1)]
targets_or = [0, 1, 1, 1]

# Initialize weights and bias
w1, w2, bias = 0.0, 0.0, 0.0
lr = 0.1  # Learning rate

# Define predict function
def predict(x1, x2):
    return 1 if (w1 * x1 + w2 * x2 + bias) >= 0.5 else 0

# Training loop
for _ in range(10):
    for (x1, x2), t in zip(inputs, targets_or):
        y = predict(x1, x2)
        error = t - y
        w1 += lr * error * x1
        w2 += lr * error * x2
        bias += lr * error

print("\nOR Gate Predictions:")
for x in inputs:
    print(x, "->", predict(x[0], x[1]))