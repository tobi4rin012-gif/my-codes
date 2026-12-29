X = [[0,0], [0,1], [1,0], [1,1]]
Y = [0, 0, 0, 1]

w1 = 0.0
w2 = 0.0
b = 0.0

learning_rate = 0.1
epochs = 10000

def sigmoid(x):
    return 1 / (1 + 2.71828 ** (-x))

for epoch in range(epochs):

    for i in range(4):

        z = X[i][0]*w1 + X[i][1]*w2 + b
        output = sigmoid(z)

        error = Y[i] - output

        w1 += learning_rate * error * output * (1-output) * X[i][0]
        w2 += learning_rate * error * output * (1-output) * X[i][1]
        b += learning_rate * error * output * (1-output)

print("ANN Predictions")

for x in X:
    z = x[0]*w1 + x[1]*w2 + b
    output = sigmoid(z)

    if output >= 0.5:
        print(x, "=", 1)
    else:
        print(x, "=", 0)