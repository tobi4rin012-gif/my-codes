from sklearn.linear_model import LinearRegression

# Dataset
X = [[1], [2], [3], [4], [5]]
y = [20, 35, 50, 65, 80]

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Prediction
prediction = model.predict([[6]])

print("Predicted Marks:", prediction[0])

