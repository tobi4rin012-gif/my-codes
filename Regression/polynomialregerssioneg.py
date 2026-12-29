from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline

X = [[1], [2], [3], [4], [5]]
y = [2, 8, 18, 32, 50]

model = make_pipeline(
    PolynomialFeatures(degree=2),
    LinearRegression()
)

model.fit(X, y)

prediction = model.predict([[6]])

print("Predicted Value:", prediction[0])