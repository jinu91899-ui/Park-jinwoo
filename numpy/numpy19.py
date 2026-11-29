import numpy as np
from numpy.random import uniform
n_data = 5
preds = uniform(-10, 10, n_data).round(2)
labels = uniform(-10, 10, n_data).round(2)
preds1 = uniform(-2, 2, n_data)

print("preds:", preds)
print("labels:", labels,"\n")
squared_errors = ((preds - labels) **2).round(2)
abs_errors = (np.abs(preds - labels)).round(2)
numerator = np.e ** preds1
denominator = numerator.sum()
softmax = numerator / denominator


mse = squared_errors.mean()
mae = abs_errors.mean()
print("squared errors:", squared_errors)
print("absolute errors:", abs_errors)
print("MSE:", mse)
print("MAE:", mae)
print("preds1: ", preds1)
print(numerator)
print(denominator)
print(f"softmax:", softmax)
print(f"sum of softmax: {softmax.sum()}")