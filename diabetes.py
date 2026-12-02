from numpy import loadtxt
from keras.models import Sequential
from keras.layers import Dense
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from matplotlib import pyplot as plt

# load the dataset

data = loadtxt("pima-indians-diabetes.csv", delimiter = ',')

# split into input (X) and output (y) variables

X = data[:, :-1]
y = data[:, -1]

print(f'X shape = {X.shape}')
print(f'y shape = {y.shape}')

# split dataset into train and test

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# define the keras model

model = Sequential()
model.add(Dense(8, input_dim=8, activation='relu'))
model.add(Dense(64, activation='relu'))
model.add(Dense(32, activation='relu'))
model.add(Dense(16, activation='relu'))
model.add(Dense(8, activation='relu'))
model.add(Dense(1, activation='sigmoid'))
model.compile(loss='binary_crossentropy', metrics=['accuracy'])

# fit the keras model on the dataset

history = model.fit(X_train, y_train, epochs=120, batch_size=32)

# plot loss value

plt.plot(history.history['loss'])
plt.show()
plt.plot(history.history['accuracy'])
plt.show()

# evaluate the keras model

model.evaluate(X_test, y_test)

y_proba = model.predict(X_test)
y_pred = (y_proba > 0.5).astype(int)

print(classification_report(y_test, y_pred))