import numpy as np
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split


data = pd.read_csv('car.data')

encoder = LabelEncoder()

buying = encoder.fit_transform(list(data['buying']))
maint = encoder.fit_transform(list(data['maint']))
door = encoder.fit_transform(list(data['door']))
persons = encoder.fit_transform(list(data['persons']))
lug_boot = encoder.fit_transform(list(data['lug_boot']))
safety = encoder.fit_transform(list(data['safety']))
cls = encoder.fit_transform(list(data['class']))

X = list(zip(buying, maint, door, persons, lug_boot, safety))
y = list(cls)

x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.1)

model = KNeighborsClassifier(n_neighbors=9)

model.fit(x_train, y_train)

acc = model.score(x_train, y_train)
print(acc)

predictions = model.predict(x_test)

for i in range(len(predictions)):
    print(f'Prediction: {predictions[i]} - Value: {y_test[i]}')
    print('-----------------------------------------------')

