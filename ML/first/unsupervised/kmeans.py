from sklearn.cluster import KMeans
from sklearn.preprocessing import scale
from sklearn.datasets import load_digits


digits = load_digits()

data = scale(digits.data)
# y = digits.target

print(digits)
print()
print(data)
