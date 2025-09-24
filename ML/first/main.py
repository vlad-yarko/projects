import pandas as pd
import numpy as np
from sklearn import linear_model
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
from matplotlib import style
import pickle

df = pd.read_csv('student-mat.csv', sep=";")
df = df[ ['G1', 'G2', 'G3', 'studytime', 'failures', 'absences'] ]
predict_value = df[['G3']]
X = np.array(df.drop('G3', axis=1))
y = np.array(predict_value)
x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.2)


def create_model():
    linear = linear_model.LinearRegression()
    linear.fit(x_train, y_train)
    with open('model.pickle', 'wb') as file:
        pickle.dump(linear, file)


def predict():
    with open('model.pickle', 'rb') as file:
        model = pickle.load(file)
        predictions = model.predict(x_test)
    return predictions


# create_model()


# data = predict()
# for i in range(len(data)):
#     print(f'Data - {x_test[i]}')
#     print(f'Correct prediction - {y_test[i]}')
#     print(f'Prediction - {data[i]}')



style.use('ggplot')
plt.plot(1, 2)
plt.show()
