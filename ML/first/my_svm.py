from sklearn.model_selection import train_test_split
from sklearn.datasets import load_breast_cancer
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score


data = load_breast_cancer()

data_names = data.feature_names
target_names = data.target_names

X = data.data
y = data.target


x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model_svm = SVC(
    kernel='linear'
)

model_svm.fit(x_train, y_train)

predictions = model_svm.predict(x_test)


accuracy = accuracy_score(y_test, predictions)

print(accuracy)
