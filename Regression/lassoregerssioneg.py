from sklearn.linear_model import Lasso

X = [[1000,2],[1500,3],[2000,3],[2500,4],[3000,5]]
y = [20,30,40,50,60]

model = Lasso(alpha=0.1)

model.fit(X, y)

prediction = model.predict([[2200,3]])

print("Predicted Price:", prediction[0])

print("Feature Weights:", model.coef_)
