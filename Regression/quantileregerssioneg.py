from sklearn.linear_model import QuantileRegressor

X = [[1], [2], [3], [4], [5]]
y = [10, 20, 30, 40, 50]

model = QuantileRegressor(
    quantile=0.5,
    alpha=0
)

model.fit(X, y)

prediction = model.predict([[6]])

print("Predicted Median:", prediction[0])