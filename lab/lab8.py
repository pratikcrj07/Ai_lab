inputs = [(0,0), (0,1), (1,0), (1,1)]
targets_and = [0, 0, 0, 1]

w1, w2, bias = 0.0, 0.0, 0.0
lr = 0.1

def predict(x1, x2):
    return 1 if (x1*w1 + x2*w2 + bias) >= 1 else 0

for _ in range(10):
    for (x1, x2), t in zip(inputs, targets_and):
        y = predict(x1, x2)
        error = t - y
        w1 += lr * error * x1
        w2 += lr * error * x2
        bias += lr * error

print("\nAND Gate Predictions:")
for x in inputs:
    print(x, "->", predict(x[0], x[1]))