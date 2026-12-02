from numpy import loadtxt
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.datasets import mnist
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from matplotlib import pyplot as plt
import numpy as np

# load the dataset
(x_train_full, y_train_full), (x_test, y_test) = mnist.load_data()

print(np.unique(x_train_full))

# normalize pixel values
x_train_full = x_train_full.astype('float32') / 255.0
x_test = x_test.astype('float32') / 255.0

# flatten images
x_train_full = x_train_full.reshape(-1, 28*28)
x_test = x_test.reshape(-1, 28*28)

# optionally split train into train/validation
X_train, X_val, y_train, y_val = train_test_split(x_train_full, y_train_full, test_size=0.2)

# define the keras model
model = Sequential()
model.add(Dense(128, input_dim=28*28, activation='relu'))
model.add(Dense(64, activation='relu'))
model.add(Dense(10, activation='softmax'))  # 10 classes (digits 0-9)

# compile the model
model.compile(loss='sparse_categorical_crossentropy', metrics=['accuracy'])

# fit the keras model on the dataset
history = model.fit(X_train, y_train, epochs=10, batch_size=32, validation_data=(X_val, y_val))

# plot loss and accuracy
plt.plot(history.history['loss'], label='train_loss')
plt.plot(history.history['val_loss'], label='val_loss')
plt.legend()
plt.show()

plt.plot(history.history['accuracy'], label='train_acc')
plt.plot(history.history['val_accuracy'], label='val_acc')
plt.legend()
plt.show()

# evaluate the keras model
metrics_train = model.evaluate(X_train, y_train)
print("Train metrics:", metrics_train)

metrics_val = model.evaluate(X_val, y_val)
print("Validation metrics:", metrics_val)

metrics_test = model.evaluate(x_test, y_test)
print("Test metrics:", metrics_test)

# predict classes
probs = model.predict(x_test)
y_pred_test = probs.argmax(axis=1)

# classification report
print(classification_report(y_test, y_pred_test))
