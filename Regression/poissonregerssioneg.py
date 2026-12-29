from sklearn.linear_model import PoissonRegressor

X = [[1], [2], [3], [4], [5]]
y = [10, 15, 20, 30, 40]

model = PoissonRegressor()

model.fit(X, y)

prediction = model.predict([[6]])

print("Predicted Customers:", prediction[0])