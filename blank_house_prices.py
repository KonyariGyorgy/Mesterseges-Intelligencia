import pandas as pd
import numpy as np
from keras.models import Sequential
from keras.layers import Dense
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

# Adatok beolvasasa

train_data = pd.read_csv("house_prices_train.csv")
test_data = pd.read_csv("house_prices_test.csv")

# Tulajdonsagok kivalasztasa

features = ["OverallQual", "GrLivArea", "GarageArea", "YearBuilt"]

X_train = train_data[features]
y_train = train_data['SalesPrice']
X_test = test_data[features]

# NaN ertekek csereje atlagra

X_train = X_train.fillna(X_train.mean())
X_test = X_test.fillna(X_test.mean)

# model felepitese

model = Sequential()
model.add(Dense(25, input_dim=len(features), activation='relu'))
model.add(Dense(32, activation='relu'))
model.add(Dense(8, activation='relu'))
model.add(Dense(1))
model.compile(loss='mean_squared_error')

# Tanitas

history = model.fit(X_train, y_train, epochs=40, batch_size=32)

#Modell teljesitmenyenek a merese

y_pred = model.predict(X_train)

mae = mean_absolute_error(y_train, y_pred)
print(f'MAE = {mae}')

mse = mean_squared_error(y_train, y_pred)
print(f'MSE = {mse}')

r2 = r2_score(y_train, y_pred)
print(f'R2 = {r2}')

# Teszt adathalmazra elorejelzes

# Extra: Eredmenyek kimentese
