
import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from sklearn.model_selection import train_test_split
from pathlib import Path

print("EdgeMind Four-Class CNN Training")

X = np.load("dataset/X.npy").astype(np.float32)
y = np.load("dataset/y.npy").astype(np.int64)

X = X[..., np.newaxis]

print("Dataset:", X.shape)
print("Labels:", y.shape)

# Stratified split: preserve class proportions
X_train, X_val, y_train, y_val = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

print("Training samples:", len(X_train))
print("Validation samples:", len(X_val))

model = keras.Sequential([
    layers.Input(shape=(13, 63, 1)),

    layers.Conv2D(16, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    layers.Conv2D(32, (3, 3), activation="relu"),
    layers.GlobalAveragePooling2D(),

    layers.Dense(16, activation="relu"),
    layers.Dense(4, activation="softmax")
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

history = model.fit(
    X_train,
    y_train,
    validation_data=(X_val, y_val),
    epochs=40,
    batch_size=4,
    verbose=1
)

loss, accuracy = model.evaluate(X_val, y_val, verbose=0)

print("\nValidation loss:", loss)
print("Validation accuracy:", accuracy)

Path("models").mkdir(exist_ok=True)

model.save("models/edgemind_model.keras")

print("\nFour-class model saved successfully!")
